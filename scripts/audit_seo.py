#!/usr/bin/env python3
"""Valide les signaux SEO et agents IA après un build Hugo de production.

Usage : python3 scripts/audit_seo.py public
Aucune dépendance tierce et aucun accès réseau.
"""

from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import json
import re
import struct
import sys
import xml.etree.ElementTree as ET

BASE_URL = "https://laminutecyber.fr/"
SECTIONS = ("news", "vulnerabilités", "attaques", "histoires")
AI_BOTS = (
    "OAI-SearchBot", "ChatGPT-User", "Claude-SearchBot", "Claude-User",
    "PerplexityBot", "Perplexity-User", "GPTBot", "ClaudeBot",
    "Google-Extended", "Applebot-Extended", "CCBot", "Bytespider",
    "meta-externalagent", "Amazonbot",
)
KEY_PAGES = (
    "index.html", "contact/index.html", "privacy/index.html", "terms/index.html",
    "authors/index.html", "authors/gabin/index.html", "authors/lucas/index.html",
    *(f"{section}/index.html" for section in SECTIONS),
)


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.metas = []
        self.links = []
        self.jsonld = []
        self.title = ""
        self._in_title = False
        self._in_jsonld = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta":
            self.metas.append(attrs)
        elif tag == "link":
            self.links.append(attrs)
        elif tag == "title":
            self._in_title = True
        elif tag == "script" and attrs.get("type") == "application/ld+json":
            self._in_jsonld = True
            self.jsonld.append("")

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "script" and self._in_jsonld:
            self._in_jsonld = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_jsonld:
            self.jsonld[-1] += data

    def meta(self, key):
        return [
            meta.get("content", "") for meta in self.metas
            if (meta.get("name") or meta.get("property")) == key
        ]

    def first_meta(self, key):
        values = self.meta(key)
        return values[0] if values else ""

    def canonical(self):
        return next(
            (link.get("href", "") for link in self.links if link.get("rel") == "canonical"),
            "",
        )


class Audit:
    def __init__(self, root):
        self.root = root
        self.errors = []
        self.articles = {}
        self.html_pages = 0
        self.jsonld_blocks = 0

    def check(self, condition, message):
        if not condition:
            self.errors.append(message)

    def parse_page(self, path):
        parser = PageParser()
        parser.feed(path.read_text(encoding="utf-8"))
        return parser

    def target_for_url(self, url):
        path = unquote(urlsplit(url).path).lstrip("/")
        target = self.root / path
        if not path:
            return self.root / "index.html"
        if path.endswith("/"):
            return target / "index.html"
        return target

    def check_internal_url(self, url, context):
        self.check(url.startswith(BASE_URL), f"{context} : URL hors production : {url}")
        if url.startswith(BASE_URL):
            self.check(self.target_for_url(url).exists(), f"{context} : cible absente : {url}")

    def run(self):
        self.check(self.root.is_dir(), f"Dossier de build absent : {self.root}")
        if self.errors:
            return self.finish()

        for relative in ("robots.txt", "sitemap.xml", "llms.txt", "llms-full.txt", "img/seo/default-og.png"):
            self.check((self.root / relative).is_file(), f"Fichier requis absent : {relative}")

        for path in self.root.rglob("*.html"):
            relative = str(path.relative_to(self.root))
            self.html_pages += 1
            page = self.parse_page(path)
            canonical = page.canonical()
            if canonical:
                self.check(canonical.startswith(BASE_URL), f"{relative} : canonique invalide : {canonical}")
            for raw in page.jsonld:
                self.jsonld_blocks += 1
                try:
                    data = json.loads(raw)
                except json.JSONDecodeError as error:
                    self.errors.append(f"{relative} : JSON-LD invalide : {error}")
                    continue
                self.check(isinstance(data, dict), f"{relative} : la racine JSON-LD n’est pas un objet")
                if not isinstance(data, dict):
                    continue
                graph = data.get("@graph")
                self.check(isinstance(graph, list), f"{relative} : @graph absent ou invalide")
                if not isinstance(graph, list):
                    continue
                for node in graph:
                    self.check(isinstance(node, dict), f"{relative} : nœud JSON-LD invalide")
                    if not isinstance(node, dict):
                        continue
                    if node.get("@type") in ("Article", "NewsArticle"):
                        url = node.get("url", "")
                        self.check(url not in self.articles, f"{relative} : article JSON-LD dupliqué : {url}")
                        self.articles[url] = (relative, page, node, graph)

        self.check(bool(self.articles), "Aucun article JSON-LD trouvé")
        for url, (relative, page, article, graph) in self.articles.items():
            for field in (
                "headline", "description", "datePublished", "dateModified", "author",
                "publisher", "image", "mainEntityOfPage",
            ):
                self.check(bool(article.get(field)), f"{relative} : champ Article absent : {field}")
            self.check(bool(page.first_meta("description")), f"{relative} : meta description absente")
            self.check(page.canonical() == url, f"{relative} : canonique différente de l’URL Article")
            self.check(bool(page.meta("og:image")), f"{relative} : og:image absent")
            image_url = article.get("image", {}).get("url", "")
            self.check(image_url in page.meta("og:image"), f"{relative} : image Article/Open Graph différente")
            self.check(
                any(author.get("name") != "La Minute Cyber" for author in article.get("author", [])),
                f"{relative} : auteur générique ou absent",
            )
            self.check(
                any(node.get("@type") == "Organization" and node.get("logo") for node in graph),
                f"{relative} : logo de l’éditeur absent",
            )
            for field in ("datePublished", "dateModified"):
                try:
                    datetime.fromisoformat(article[field].replace("Z", "+00:00"))
                except (KeyError, ValueError, AttributeError):
                    self.errors.append(f"{relative} : date ISO invalide : {field}")

        for relative in KEY_PAGES:
            path = self.root / relative
            self.check(path.is_file(), f"Page clé absente : {relative}")
            if not path.is_file():
                continue
            page = self.parse_page(path)
            self.check(bool(page.title), f"{relative} : title absent")
            self.check(bool(page.first_meta("description")), f"{relative} : meta description absente")
            self.check(bool(page.meta("og:image")), f"{relative} : og:image absent")
            self.check(page.canonical().startswith(BASE_URL), f"{relative} : canonique absente ou invalide")

        home = self.parse_page(self.root / "index.html")
        self.check("cybersécurité" in home.title.casefold(), "Le title de l’accueil ne décrit pas le sujet")
        section_descriptions = {
            self.parse_page(self.root / f"{section}/index.html").first_meta("description")
            for section in SECTIONS
        }
        self.check(len(section_descriptions) == len(SECTIONS), "Les descriptions des rubriques ne sont pas uniques")

        self.check_sitemap()
        self.check_robots()
        self.check_llms()
        self.check_rss()
        self.check_social_image()
        return self.finish()

    def check_sitemap(self):
        try:
            root = ET.parse(self.root / "sitemap.xml").getroot()
        except (ET.ParseError, FileNotFoundError) as error:
            self.errors.append(f"Sitemap invalide : {error}")
            return
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        urls = root.findall("s:url", ns)
        locations = [url.findtext("s:loc", default="", namespaces=ns) for url in urls]
        self.check(len(locations) == len(set(locations)), "Le sitemap contient des URL dupliquées")
        self.check(not root.findall(".//s:changefreq", ns), "changefreq inutile encore présent dans le sitemap")
        self.check(not root.findall(".//s:priority", ns), "priority inutile encore présente dans le sitemap")
        for url_node, location in zip(urls, locations):
            self.check_internal_url(location, "Sitemap")
            lastmod = url_node.findtext("s:lastmod", default="", namespaces=ns)
            self.check(bool(lastmod), f"Sitemap : lastmod absent pour {location}")
            try:
                datetime.fromisoformat(lastmod.replace("Z", "+00:00"))
            except ValueError:
                self.errors.append(f"Sitemap : lastmod invalide pour {location} : {lastmod}")
        for article_url in self.articles:
            self.check(article_url in locations, f"Article absent du sitemap : {article_url}")
        self.sitemap_count = len(locations)

    def check_robots(self):
        path = self.root / "robots.txt"
        if not path.is_file():
            return
        text = path.read_text(encoding="utf-8")
        self.check("User-agent: *\nAllow: /" in text, "robots.txt n’autorise pas tout le site en production")
        self.check(f"Sitemap: {BASE_URL}sitemap.xml" in text, "robots.txt : URL du sitemap invalide")
        for bot in AI_BOTS:
            self.check(f"User-agent: {bot}\nAllow: /" in text, f"robots.txt : autorisation absente pour {bot}")

    def check_llms(self):
        index_path = self.root / "llms.txt"
        full_path = self.root / "llms-full.txt"
        if not index_path.is_file() or not full_path.is_file():
            return
        index = index_path.read_text(encoding="utf-8")
        full = full_path.read_text(encoding="utf-8")
        self.check(index.startswith("# La Minute Cyber\n"), "llms.txt : H1 de marque absent")
        self.check(f"Base URL: {BASE_URL}" in index, "llms.txt : Base URL absente ou invalide")
        self.check(full.startswith("# La Minute Cyber"), "llms-full.txt : H1 absent")
        for section, heading in zip(SECTIONS, ("News", "Vulnérabilités", "Attaques", "Histoires")):
            page = self.parse_page(self.root / f"{section}/index.html")
            self.check(bool(page.first_meta("description")), f"llms.txt : rubrique sans description : {section}")
            self.check(f"## {heading}\n" in index, f"llms.txt : rubrique absente : {section}")
        canonical_urls = re.findall(r"^- URL canonique : <([^>]+)>", full, re.MULTILINE)
        self.check(len(canonical_urls) == len(self.articles), "llms-full.txt : nombre d’articles différent du HTML")
        self.check(set(canonical_urls) == set(self.articles), "llms-full.txt : URL d’articles différente du HTML")
        for label, text in (("llms.txt", index), ("llms-full.txt", full)):
            urls = re.findall(r"\[[^\]]*\]\((https://laminutecyber\.fr/[^)]+)\)", text)
            urls += re.findall(r"URL canonique : <(https://laminutecyber\.fr/[^>]+)>", text)
            for url in urls:
                self.check_internal_url(url, label)
        self.llms_link_count = sum(
            len(re.findall(r"\[[^\]]*\]\((https://laminutecyber\.fr/[^)]+)\)", text))
            for text in (index, full)
        ) + len(canonical_urls)

    def check_rss(self):
        feeds = list(self.root.rglob("index.xml"))
        self.check(bool(feeds), "Aucun flux RSS trouvé")
        for feed in feeds:
            try:
                channel = ET.parse(feed).getroot().find("channel")
            except ET.ParseError as error:
                self.errors.append(f"{feed.relative_to(self.root)} : RSS XML invalide : {error}")
                continue
            self.check(channel is not None, f"{feed.relative_to(self.root)} : channel RSS absent")
            if channel is None:
                continue
            description = channel.findtext("description", default="")
            self.check(bool(description), f"{feed.relative_to(self.root)} : description RSS absente")
            self.check("Recent content" not in description, f"{feed.relative_to(self.root)} : description RSS anglaise")
            self.check(channel.findtext("language") == "fr-FR", f"{feed.relative_to(self.root)} : langue RSS invalide")
            atom = channel.find("{http://www.w3.org/2005/Atom}link")
            self.check(atom is not None, f"{feed.relative_to(self.root)} : atom:self absent")
            for item in channel.findall("item"):
                link = item.findtext("link", default="")
                self.check(link.startswith(BASE_URL), f"{feed.relative_to(self.root)} : lien RSS invalide : {link}")
        home_path = self.root / "index.xml"
        if home_path.is_file():
            channel = ET.parse(home_path).getroot().find("channel")
            links = {item.findtext("link", default="") for item in channel.findall("item")}
            self.check(links == set(self.articles), "Le flux RSS principal ne contient pas exactement tous les articles")
            for link in links:
                self.check_internal_url(link, "RSS principal")
        self.rss_count = len(feeds)

    def check_social_image(self):
        path = self.root / "img/seo/default-og.png"
        if not path.is_file():
            return
        data = path.read_bytes()[:24]
        self.check(data[:8] == b"\x89PNG\r\n\x1a\n", "Carte sociale : PNG invalide")
        if len(data) >= 24:
            width, height = struct.unpack(">II", data[16:24])
            self.check((width, height) == (1200, 630), f"Carte sociale : dimensions {width}x{height} au lieu de 1200x630")

    def finish(self):
        if self.errors:
            print(f"Échec de l’audit SEO : {len(self.errors)} erreur(s)", file=sys.stderr)
            for error in self.errors[:60]:
                print(f"- {error}", file=sys.stderr)
            if len(self.errors) > 60:
                print(f"- … {len(self.errors) - 60} autres erreurs", file=sys.stderr)
            return 1
        print(
            "Audit SEO OK : "
            f"{len(self.articles)} articles, {self.html_pages} pages HTML, "
            f"{self.jsonld_blocks} blocs JSON-LD, {self.sitemap_count} URL sitemap, "
            f"{self.rss_count} flux RSS, {self.llms_link_count} liens llms vérifiés."
        )
        return 0


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "public")
    return Audit(root).run()


if __name__ == "__main__":
    sys.exit(main())
