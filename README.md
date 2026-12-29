# Audit SEO technique sur Firebase Hosting

![Audit SEO technique avec Google Search Console et Bing Webmaster Tools](couverture.jpg)

[Portfolio de Bruno Biolzi](https://github.com/BB-DIGITAL-FRANCE) · [Étude de cas complète](https://bb-digital-solutions.web.app/realisations/sitemap-firebase-google-search-console-bing)

## Un sitemap accessible, mais un rapport à éclaircir

Google Search Console signalait une difficulté de récupération du sitemap. J’ai comparé le rapport des sitemaps, le test en direct et les informations de Bing Webmaster Tools. Chacun répond à une question différente.

![Test en direct dans Search Console du 25 décembre 2026 montrant que Google a accédé au sitemap](capture.jpg)

Le 25 décembre, Google a pu accéder au fichier XML pendant le test. Ce résultat confirme sa disponibilité à cet instant. Pour savoir quelles pages apparaissent dans les résultats, je contrôle ensuite les URL qu’il contient.

## Lecture des statistiques d’exploration

Dans l’export Search Console du 28 décembre 2026, les demandes d’exploration du site se répartissent ainsi.

| Réponse | Part des demandes | Contrôle à effectuer |
| --- | ---: | --- |
| 200 | 87,23 % | Vérifier le contenu réellement servi |
| 301 | 2,13 % | Contrôler la destination et actualiser les liens internes |
| 404 | 10,64 % | Identifier les adresses demandées et leur origine |

Une même adresse peut être demandée plusieurs fois. Ces pourcentages décrivent les requêtes du robot. Ils ne permettent pas de déduire combien de pages distinctes sont introuvables.

## Refaire les contrôles

Téléchargez [controle.py](controle.py) et [reponses.csv](reponses.csv) dans le même dossier. Le script Python vérifie la cohérence des pourcentages du relevé avant de les afficher.

```sh
python controle.py
```

Pour comparer avec la réponse actuelle du serveur, ouvrez PowerShell et exécutez cette commande.

```powershell
Invoke-WebRequest -Uri 'https://bb-digital-solutions.web.app/sitemap.xml' -UseBasicParsing | Select-Object StatusCode, RawContentLength
```

[Consulter le sitemap](https://bb-digital-solutions.web.app/sitemap.xml) · [Voir le CRM](https://github.com/BB-DIGITAL-FRANCE/crm-espace-client) · [Voir le traitement CSV](https://github.com/BB-DIGITAL-FRANCE/prospection-b2b-python)
