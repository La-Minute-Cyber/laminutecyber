---
title: "ILOVEYOU : le 4 mai 2000, une déclaration d'amour piégée submerge les messageries"
coverTitle: "Ver ILOVEYOU"
coverKicker: "4 mai 2000"
date: 2026-05-04
showHero: False
tags: ["Ver", "ILOVEYOU", "Ingénierie sociale", "Histoire", "CERT/CC"]
summary: "Le 4 mai 2000, un ver baptisé ILOVEYOU se propage par e-mail : une déclaration d'amour en pièce jointe, réexpédiée à tout le carnet d'adresses de chaque victime. Des centaines de milliers de machines sont touchées en quelques jours ; son auteur ne sera jamais condamné."
authors:
    - "gabin"
---

Le 4 mai 2000, un ver apparaît en Asie. Son e-mail a pour objet « ILOVEYOU » et pour pièce jointe LOVE-LETTER-FOR-YOU.TXT.vbs, un script Visual Basic déguisé en déclaration d'amour. Le soir même, le CERT/CC reçoit plus de 400 rapports sur plus de 420 000 machines ; au 8 mai, plus de 650 sites signalent plus de 500 000 systèmes touchés.

![Les cinq étapes de la propagation d'ILOVEYOU, de l'e-mail piégé à la réémission par chaque nouvelle victime](propagation.png)

## Un clic, pas une faille

Tant que la pièce jointe reste fermée, la machine est intacte (GAO). À l'ouverture, Windows Scripting Host l'exécute : il s'envoie via Outlook à tous les carnets d'adresses, là où Melissa ne visait que les 50 premiers destinataires. Il écrase des fichiers, piège mIRC et détourne la page de démarrage d'Internet Explorer vers WIN-BUGSFIX.exe, pour voler des mots de passe.

![Extrait de l'avis CA-2000-04 du CERT/CC, section « Electronic Mail »](cert-email.png)
*La section « Electronic Mail » de l'[avis CA-2000-04 du CERT/CC](https://web.archive.org/web/20000510221204/http://www.cert.org:80/advisories/CA-2000-04.html), publié le 4 mai 2000.*

## Des variants qui contournent les filtres

En quelques jours, il se déguise : « fwd: Joke », ou « Thanks for your purchase! » et une fausse facture de 326,92 $. Au 18 mai, la Défense compte au moins 14 versions ; le 25 mai, la Justice en recense presque 30. Agences fédérales, FMI et Parlement britannique coupent leurs réseaux. Les dommages sont estimés entre 100 millions et plus de 10 milliards de dollars ; le GAO refuse de trancher.

## Un auteur jamais condamné

Le FBI passe ses pistes à la police philippine sous vingt-quatre heures. Selon l'Associated Press, les enquêteurs suspectent Onel de Guzman, étudiant aux Philippines : sa thèse refusée décrivait un voleur de mots de passe, et des fournisseurs d'accès l'ont tracé jusqu'à chez lui. Il dit l'avoir peut-être relâché par accident. En août 2000, les charges sont abandonnées, aucune loi philippine ne réprimant alors spécifiquement les crimes informatiques. La loi RA 8792 (14 juin 2000) punit l'introduction de virus de 100 000 pesos d'amende et de six mois à trois ans de prison, sans effet rétroactif. Le 15 mai, Microsoft annonçait une mise à jour d'Outlook bloquant les pièces jointes exécutables.

Vingt-six ans plus tard, le phishing industriel repose sur le même ressort : un message de confiance, et un clic. Richard Pethia, directeur du CERT/CC, le disait au Sénat en mai 2000 : « user beware » est inacceptable.

## Sources

- [CERT/CC, avis CA-2000-04 « Love Letter Worm » (4-9 mai 2000)](https://web.archive.org/web/20000510221204/http://www.cert.org:80/advisories/CA-2000-04.html) — aussi dans le [PDF du SEI « 2000 CERT Advisories »](https://www.sei.cmu.edu/documents/507/2000_019_001_496188.pdf)
- [GAO, témoignage T-AIMD-00-181 devant le Sénat, 18 mai 2000](https://www.govinfo.gov/content/pkg/GAOREPORTS-T-AIMD-00-181/html/GAOREPORTS-T-AIMD-00-181.htm)
- [Audition « Internet Security and Privacy », Comité de la magistrature du Sénat, 25 mai 2000](https://www.govinfo.gov/content/pkg/CHRG-106shrg73464/html/CHRG-106shrg73464.htm)
- [Microsoft, communiqué du 15 mai 2000 (Outlook Email Security Update)](https://news.microsoft.com/source/2000/05/15/microsoft-to-deliver-major-outlook-security-solution-to-help-protect-customers-against-computer-viruses/)
- [République des Philippines, Republic Act No. 8792, 14 juin 2000, section 33](https://lawphil.net/statutes/repacts/ra2000/ra_8792_2000.html)
- [Associated Press via CBC News, « Charges dropped against Love Bug suspect », 21 août 2000](https://www.cbc.ca/news/science/charges-dropped-against-love-bug-suspect-1.249412)
