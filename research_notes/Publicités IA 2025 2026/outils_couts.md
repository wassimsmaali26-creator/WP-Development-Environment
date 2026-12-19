# Outils et coûts pour produire des publicités IA (fin 2026, petit vendeur / freelance)

Note de méthode : recherche faite le 19/12/2026. Les pages des sites n'ont pas pu être ouvertes (WebFetch bloqué par le réseau de la session : llms.blog, agentpedia.codes, kovastudiopro.com refusés). Tous les chiffres viennent donc des extraits des résultats de recherche, presque toujours des blogs comparatifs ou affiliés, pas des pages de prix officielles. Les sources se contredisent souvent : les écarts sont signalés. Prix en USD sauf mention contraire, hors TVA.

## 1. Générateurs vidéo IA (Veo, Kling, Runway, Hailuo, Seedance, Pika, Luma, Sora)

### Takeaway
Fin 2026, une seconde de vidéo IA coûte entre environ 0,05 $ (Hailuo, Seedance Fast) et 0,40 $ (Veo 3.1 Standard) via API, et les abonnements d'entrée sont à 8-20 $/mois. Le droit d'usage commercial commence presque toujours au premier palier payant (Luma : 30 $/mois). Sora n'est plus vendu par OpenAI.

### Cited Findings
**Veo 3.1 (Google)**
- API officielle : 0,40 $/s en 720p/1080p, 0,60 $/s en 4K, audio synchronisé inclus. Veo Fast ≈ 0,10 $/s (720p), 0,12 $/s (1080p), 0,30 $/s (4K). Lite ≈ 0,08 $/s en 1080p — [buildmvpfast](https://www.buildmvpfast.com/api-costs/ai-video), [toolindex](https://toolindex.net/blog/ai-video-generators-price-per-second-2026), synthèse de recherche
- Une seule source dit que Google a retiré les previews Veo 3.1 Standard/Fast/Lite de l'API Gemini le 22/10/2026 (non confirmé) — [atlascloud](https://www.atlascloud.ai/blog/tips/cheapest-ai-video-generation-api-2026)
- Côté grand public, l'outil Flow fonctionne avec des crédits inclus dans les abonnements Google : AI Plus 4,99 $/mois (200 crédits), AI Pro 19,99 $ (1 000), AI Ultra 99,99 $ (10 000) ou 199,99 $ (25 000). Coût par vidéo : Lite 10 crédits, Fast 20, Quality 100 — [scenemakers.club](https://scenemakers.club/guides/ai-video-tool-prices)
- Usage commercial des vidéos Flow avec AI Pro « non confirmé » selon un comparatif — [techyorker](https://techyorker.com/image-to-video-ai-for-beginners/)

**Kling (Kuaishou)**
- Abonnements : Standard 10 $/mois (660 crédits), 8,80 $ le premier mois en promo ; Pro 37 $ (3 000 crédits), 32,56 $ en promo ; ensuite Premier et Ultra+ (57 000 crédits). -34 % en annuel — [magichour](https://magichour.ai/blog/kling-ai-pricing), [eesel](https://www.eesel.ai/blog/kling-ai-pricing), [felloai](https://felloai.com/kling-ai-pricing/)
- Tous les paliers payants incluent l'usage commercial, la 1080p/4K et le retrait du filigrane. Le plan gratuit ne permet pas l'usage commercial — [camclo3d](https://camclo3d.com/blog/kling-ai-pricing), [cloudspress](https://www.cloudspress.com/image-to-video-ai-generators-for-marketers/)
- API Kling 3.0 : 0,112 $/s sans audio, 0,168 $/s avec audio natif — [studio.viton13](https://studio.viton13.com/guides/ai-video-generator-pricing-compared-for-business)

**Runway**
- Standard 15 $/mois (12 $ en annuel), 625 crédits. Gratuit : 125 crédits une seule fois. Unlimited 95 $/mois (générations illimitées, upscale 4K) — [mindstudio](https://www.mindstudio.ai/blog/seedance-2-runway-vs-dreamina-comparison)
- API Gen-4.5 : 12 crédits/s, soit 0,12 $/s (crédit à 0,01 $), mais une autre source annonce environ 0,25 $/s. Contradiction non résolue — synthèse de recherche ([aitoolsbakery](https://aitoolsbakery.com/blog/ai-video-generator-pricing-compared/), [toolindex](https://toolindex.net/blog/ai-video-generators-price-per-second-2026))
- Runway propose aussi Seedance 2.0 dès le plan Standard. Via l'API : 1,80 $ pour 5 s en 720p, 2 $ en 1080p — [mindstudio](https://www.mindstudio.ai/blog/seedance-2-runway-vs-dreamina-comparison)

**Seedance (ByteDance) / Dreamina-CapCut**
- API Seedance 2.0 : environ 0,07-0,14 $/s selon une source, 0,24 $/s pour 2.0 Fast selon une autre (contradiction) — [atlascloud](https://www.atlascloud.ai/blog/case-studies/seedance-2.0-pricing-full-cost-breakdown-2026), synthèse
- Dreamina en 720p : 37 crédits/s (Seedance 2.5), 17 (2.0), 8 (2.0 Fast), 5 (Mini). Gratuit : 120 crédits/jour aux États-Unis (environ un clip de 5 s), avec filigrane — [ai-media-studio](https://www.ai-media-studio.com/dreamina-pricing), [magichour](https://magichour.ai/blog/seedance-20-pricing)
- Prix d'entrée Dreamina selon les sources : 9,60 $, 15 $ ou 18-84 $/mois (variation régionale ou promos) — idem
- Un clip de 8 s en 720p coûterait environ 1,30 $ sur Dreamina et 3,12 $ en 1080p. Runway est le plus cher dans ce comparatif — [mindstudio](https://www.mindstudio.ai/blog/seedance-2-runway-vs-dreamina-comparison)

**Hailuo (MiniMax)**
- Hailuo 2.3 Fast : à partir d'environ 0,19 $ pour une vidéo de 6 s en 768p. Hailuo 02 : 0,045-0,10 $/s, surtout sans son — synthèse de recherche ([atlascloud](https://www.atlascloud.ai/blog/tips/cheapest-ai-video-generation-api-2026))

**Pika**
- Pas de crédits mensuels ni de licence commerciale en gratuit. Plans payants dès environ 8-10 $/mois. Contradiction : certaines sources donnent la licence commerciale dès Starter/Standard, une autre seulement dès Creator (35 $/mois) — [forasoft](https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/sora-runway-pika-kling-luma-api-pricing-integration), [layer3labs](https://www.layer3labs.io/guides/best-ai-video-generators)

**Luma (Ray3 / Ray3.14)**
- Lite 9,99 $/mois, explicitement non commercial. Plus environ 30 $/mois : premier palier commercial, 10 000 crédits. Pro 90 $, Ultra 300 $ — [genra.ai](https://genra.ai/blog/luma-ray3-complete-guide-review)

**Sora (OpenAI)**
- OpenAI ne vend plus Sora. Les dates divergent : arrêt de l'app, de sora.com et de l'API le 24/03/2026 selon une source ; selon une autre, fermeture de l'app le 26/04/2026 et retrait de l'API Sora 2 le 24/09/2026. Seul accès restant : Azure OpenAI (Microsoft), Sora 2 à 0,10 $/s en 720p au 30/11/2026 — [aibusinessweekly](https://aibusinessweekly.net/p/sora-pricing), [axis-intelligence](https://axis-intelligence.com/sora-alternatives-complete-guide/)

**Général**
- Pour un même modèle, le prix chez un revendeur peut varier jusqu'à x2 — [atlascloud](https://www.atlascloud.ai/blog/tips/cheapest-ai-video-generation-api-2026)
- Les plans gratuits de Kling, Pika et Higgsfield n'autorisent pas l'usage commercial — [cloudspress](https://www.cloudspress.com/image-to-video-ai-generators-for-marketers/)

### Inferences
- Exemple : une pub de 15 s faite de 3 plans de 5 s, en comptant environ 3 essais par plan (≈45 s générées), coûte environ 2-5 $ avec Kling ou Seedance et environ 18 $ avec Veo 3.1 Standard via API. Ce sont des calculs faits à partir des tarifs par seconde, pas un chiffre trouvé dans une source.
- Pour un petit vendeur, un abonnement Kling Standard (10 $), Dreamina d'entrée ou Google AI Pro (19,99 $) suffit pour tester. Vérifier la licence commerciale (Luma Lite et Pika d'entrée ne la donnent pas, et elle n'est pas confirmée pour Flow).

### Gaps
- Pages de prix officielles non consultées (fetch bloqué). Les annonces de Kling 4.0 et Seedance 2.5 n'ont pas pu être vérifiées.
- Prix Pika par seconde non trouvé. Coût en crédits de Runway Gen-4.5 sur abonnement non confirmé.
- Conditions de licence détaillées (propriété des sorties, indemnisation) non consultées directement.

## 2. Outils de pubs UGC IA / avatars (Arcads, Creatify, HeyGen, Synthesia, Captions/Mirage, MakeUGC, Higgsfield)

### Takeaway
Les outils d'avatars UGC coûtent de 19 à 110 $/mois en entrée. Arcads est le plus cher (environ 110 $ pour une dizaine à 50 vidéos selon les sources) ; HeyGen, Synthesia, Higgsfield et Creatify démarrent entre 15 et 29 $/mois. Une pub avatar de 30 s revient à moins de 1 $ de crédits chez HeyGen.

### Cited Findings
- **Arcads** : environ 110 $/mois en entrée, puis environ 220 $ et 550 $. Une source parle de 8 000 crédits et jusqu'à 50 vidéos UGC. Une autre dit qu'Arcads ne publie pas ses prix, donc ces chiffres sont des estimations — [wireflow](https://www.wireflow.ai/blog/arcads-pricing), [documentarytube](https://www.documentarytube.com/blog/the-best-arcads-alternatives-for-ai-ugc-ads/)
- Arcads est présenté comme l'outil du réalisme et des tests à gros volume ; Creatify et MakeUGC comme les options pas chères pour produire des variantes — [vozai](https://www.vozai.net/en/tool-comparisons/ai-ugc-video-tools-comparison-2026/)
- **Creatify** : Standard 15 $, Pro 55 $, Ultra 95 $, Business dès 195 $/mois (10/27/47/136 $ en annuel). Une autre source donne 15/19/39/55 $ — [techyorker](https://techyorker.com/seven-ai-ugc-video-tools-for-small-business-ads/), [itechguides](https://www.itechguides.com/ai-ugc-video-generators-for-beginners/)
- **MakeUGC** : prix d'entrée cité entre 29,50 et 59 $/mois. Un essai à 1 $ est mentionné par une source. En Black Friday : Starter 29,50 $, Growth 39,50 $, Pro 74,50 $ — [itechguides](https://www.itechguides.com/ai-ugc-video-generators-for-beginners/), [documentarytube](https://www.documentarytube.com/blog/the-best-arcads-alternatives-for-ai-ugc-ads/)
- **HeyGen** (novembre 2026) : Creator 29 $/mois (environ 24 $ en annuel), Pro dès 49 $, Business 149 $ + 20 $ par siège. Gratuit : 3 vidéos/mois avec filigrane — [eesel](https://www.eesel.ai/blog/heygen-pricing), [arcade](https://www.arcade.software/post/heygen-pricing)
- HeyGen Avatar IV : environ 1,50 $ la minute (look vidéo, 31 crédits) ; Creator donne environ 19-30 min par mois et ne permet pas d'acheter des crédits en plus. Une pub de 30 s en Avatar IV (look photo) coûte environ 0,67-0,77 $. API : 2,31 $/min — [novoads](https://novoads.ai/en/blog/heygen-pricing), [voyager](https://voyager.so/blog/heygen-pricing), [omidsaffari](https://omidsaffari.com/blog/heygen-pricing)
- **Synthesia** : Starter 19 $/mois (environ 14 $ en annuel), 1 250 crédits. Basic gratuit avec filigrane, téléchargement dès Starter. Pro 89 $ (6 000 crédits), Enterprise sur devis — [aistackguides](https://aistackguides.com/blog/synthesia-pricing-2026)
- **Captions (Mirage)** : Max passé de 24,99 à 29,99 $/mois (500 crédits) en novembre 2026 selon un tracker. Frontier 69,99 $ (1 400 crédits). Ce seraient des prix iOS — [make-influencer](https://make-influencer.ai/tools/pricing), [aiugcreviews](https://aiugcreviews.com/compare/higgsfield-vs-captions)
- **Higgsfield** : Starter 19 $/mois (270 crédits), Plus 59 $ (1 200), Ultra 129-375 $ selon le volume de crédits. Soldes d'hiver en décembre 2026. Plusieurs sources sont publiées par Higgsfield ou ses concurrents — [renoise](https://renoise.ai/blog/higgsfield-ai-pricing), [costbench](https://costbench.com/software/ai-video-generators/higgsfield/), [adsgen](https://adsgen.ai/blog/higgsfield-pricing)

### Inferences
- Pour un vendeur qui teste 10 à 20 pubs avatar par mois, HeyGen Creator ou Creatify Standard (15-29 $) suffisent. Arcads ne se justifie que pour beaucoup de tests de hooks par mois.
- Le coût réel tient surtout au système de crédits et aux limites de chaque palier (pas de recharge sur HeyGen Creator, téléchargement payant sur Synthesia).

### Gaps
- Pas de source fiable sur les limites qualitatives (mains, synchro des lèvres, rejet par les plateformes publicitaires) ni sur les taux de vidéos inutilisables.
- Coût par vidéo Arcads et grille officielle non confirmés.

## 3. Voix et musique IA (ElevenLabs, Suno, Udio) : licence commerciale

### Takeaway
ElevenLabs (dès 6 $/mois) et Suno (dès 10 $/mois) permettent l'usage commercial sur leurs plans payants. Udio n'est pas utilisable pour la pub fin 2026 : téléchargements coupés depuis octobre 2025.

### Cited Findings
- **ElevenLabs** : usage commercial dès Starter à 6 $/mois. Le plan gratuit n'a pas de licence commerciale. Une source affirme que les entreprises doivent passer en Scale ou plus (contradiction) — [aitoolranked](https://aitoolranked.com/categories/ai-audio), [techbloat](https://www.techbloat.com/which-ai-music-generator-is-best-for-commercial-use.html)
- **Suno** : Pro 10 $/mois (8 $ en annuel), Premier 30 $. Droits commerciaux seulement sur les morceaux téléchargés pendant un abonnement payant. Depuis le 3/09/2026, les téléchargements sont plafonnés : 20/mois en Pro, 60 en Premier. Les téléchargements d'essai en gratuit ne sont « pas éligibles à l'usage commercial » — [glad-ia-tor](https://glad-ia-tor.com/blog/industry-news/sell-ai-music-suno-udio-licensing), [arahi](https://arahi.ai/blog/suno-alternatives)
- **Udio** : accords avec UMG, Warner, Merlin et Kobalt, mais téléchargements et pistes séparées (stems) désactivés en octobre 2025. Les conditions interdiraient téléchargement et usage commercial sur tous les plans en attendant la relance sous licence — [omidsaffari](https://omidsaffari.com/blog/best-ai-music-generator), [axeetech](https://axeetech.com/suno-vs-udio/)

### Inferences
- Pour la musique d'une pub, Suno Pro ou ElevenLabs Music (dans l'abonnement ElevenLabs) sont les options sûres. Udio est à éviter.

### Gaps
- Pas de source sur des clauses propres à la pub (diffusion payante, Content ID, synchronisation). Prix exacts d'ElevenLabs au-delà de Starter non trouvés.

## 4. Images produit et pubs statiques (Pencil, AdCreative.ai, Photoroom, Canva, Midjourney, Nano Banana)

### Takeaway
Les visuels statiques coûtent peu : Photoroom 7,50-12,99 $/mois, Midjourney dès 10 $, une image Nano Banana Pro environ 0,13-0,15 $ via API. AdCreative.ai (environ 39 $) et Pencil (14 à 119 $ selon la source, jusqu'à 999 $ en entreprise) visent la pub prête à diffuser.

### Cited Findings
- **Midjourney** : Basic 10 $, Standard 30 $, Pro 60 $, Mega 120 $/mois — [dev.to](https://dev.to/mckennachapman/best-ai-image-generators-in-2026-12-tools-real-prices-and-the-cost-of-one-image-cec), [lokeshkapoor](https://lokeshkapoor.com/blog/best-ai-image-generators)
- **Canva Pro** : environ 15 $/mois, ou 144 $/an pour une personne (≈12 $/mois). Une offre à 18 $ avec -50 % a aussi été vue — [selzee](https://selzee.com/ai-ad-generator-pricing), [heyoz](https://heyoz.com/blogs/ai-ad-creative-tools)
- **AdCreative.ai** : entrée à environ 39 $/mois. 20 $/mois en annuel pendant le Black Friday (20/11/2026). Une autre source cite un plan « Startup » à 21 $ — [documentarytube](https://www.documentarytube.com/blog/choosing-an-adcreative-ai-alternative-by-budget-format-and-team/), [socialoperator](https://socialoperator.ai/learn/ai-creative-tool-pricing-index/)
- **Pencil** : Core 14 $ et Growth 55 $ sur une page ; « environ 119 $/mois » sur une autre. Offres entreprise avec service complet à 999 $/mois et plus — [selzee](https://selzee.com/ai-ad-generator-pricing), [flick.art](https://flick.art/blog/best-ai-tools-for-ad-creatives)
- **Photoroom** : Pro 12,99 $/mois ou 7,50 $ en annuel, avec 8 000 crédits IA et 1 000 exports par mois — [selzee](https://selzee.com/ai-ad-generator-pricing)
- **Nano Banana Pro (Gemini image)** : 0,15 $/image sur fal.ai, ou 0,134 $ par image 1K/2K chez un autre fournisseur. Aussi disponible dans les abonnements Gemini grand public — [dev.to](https://dev.to/mckennachapman/best-ai-image-generators-in-2026-12-tools-real-prices-and-the-cost-of-one-image-cec)

### Inferences
- Pour un vendeur e-commerce, Photoroom (détourage et mise en scène du produit) avec Canva ou Nano Banana couvre la plupart des pubs statiques pour moins de 30 $/mois.

### Gaps
- Les conditions commerciales de Midjourney (exigence du plan Pro pour les entreprises de plus d'1 M$ de CA) n'ont pas été vérifiées en 2026.

## 5. Comparer les coûts : pub IA, humaine, hybride, et marché freelance

### Takeaway
En France, une vidéo UGC humaine coûte environ 150-350 € (75-150 € pour un débutant), plus 15-30 % par mois de droits pub ; une agence facture de 300 à 5 000 $. Une pub IA coûte quelques euros en génération. Sur Fiverr, les gigs « AI UGC ads » vont de 10 à 200 $, et la demande pour l'IA vidéo explose sur Upwork et Fiverr.

### Cited Findings
**UGC humain en France**
- 150-320 € par vidéo, 75-100 € pour un débutant — [takema-studio](https://www.takema-studio.com/createurs/combien-gagne-un-createur-ugc)
- 150-350 € ; un créateur confirmé vers 350 € ou plus ; droits pub : +15 à 30 % par tranche de 30 jours — [Creator School](https://www.creatorschool.fr/blog/ugc-creator-france-guide)
- 200-450 € pour une création Meta ou TikTok avec droits pendant 6 mois — [cindysteenkeste](https://cindysteenkeste.com/en/blog/tarif-creatrice-ugc-freelance-2026)
- 700-2 000 € pour une vidéo « optimisée Ads » — [creatriceugc](https://creatriceugc.com/tarifs-ugc-2026-video-photo/)
- 49-129 € par vidéo sur les plateformes en libre-service — [esekai](https://esekai.agency/post/createur-ugc-definition-role-tarifs-marque)
- Shootime : prix fixe de 249 € HT, droits organiques inclus — [shootime](https://shootime.co/resources/blog/prix-video-ugc/)
- Freelance 100-500 €, agences 150-600 € par vidéo — [kovastudiopro](https://kovastudiopro.com/blog/prix-video-ugc-2026) (extrait de recherche)
- Agence UGC en France : souvent 1 000-5 000 €/mois au forfait — [editclub](https://www.editclub.co/fr/blog/prix-ugc/)

**IA, humain et hybride (sources surtout anglophones, souvent des vendeurs d'UGC IA)**
- Créateur UGC : 100-500 $, moyenne d'environ 198 $. Les extras (droits, whitelisting) ajoutent 25 à 150 % — [turbosurge](https://turbosurge.ai/blog/what-ai-ugc-ads-cost), [adwizards](https://adwizards.ai/blog/ugc-ai-video-ad-cost.html)
- Agence : 300-800 $ par vidéo, livrée en 7-14 jours, ou 1 000-5 000 $ selon d'autres sources — [nidaayesha](https://nidaayesha.com/2026/10/15/how-much-does-a-ugc-video-ad-cost-2026/), [inreels](https://www.inreels.ai/blog/how-much-do-ai-video-ads-cost-2026)
- IA : moins de 2 $ par vidéo avec un outil grand public, 5-50 $ de génération, ou 1-4 $ par rendu. Un guide compare une variante IA à 0,40 $ et une vidéo d'agence à 600 $ — [explainerace](https://explainerace.com/blog/ai-ugc-video-ads-cost-roi-guide), [ugcad](https://ugcad.ai/blog/ugc-agency-vs-ai-ugc/)
- Approche hybride courante : l'agence ou le créateur produit la vidéo principale, l'IA sert à tester des variantes — [forkoff](https://forkoff.xyz/blog/ugc-videos/ugc-agency-vs-in-house-vs-ai-2026)

**Marché freelance de la pub IA**
- Fiverr, gigs AI UGC : 10-15 $ en entrée (15 s), 30-60 $ en milieu de gamme, 180 $ et plus en haut de gamme. Un relevé du 13/12/2026 montre des tranches à moins de 50 $, 50-100 $ et 100-200 $. Fiverr garde 20 % — [fiverr gig $15](https://www.fiverr.com/faisalxhaaa/create-dropshipping-video-ads-tik-tok-video-ads-with-hook), [fiverr gig $180](https://www.fiverr.com/worldwit/craft-scroll-stopping-ai-ugc-video-ads-for-ecom-brands-ffb1), [usenaive](https://usenaive.ai/blogs/how-much-do-ugc-creators-make)
- Upwork, rapport In-Demand Skills (février 2026) : génération et montage vidéo IA en hausse de 329 % entre 2024 et 2025. Une autre source cite +109 % pour l'ensemble des compétences IA. La métrique exacte (dépenses ou missions) n'est pas claire — [toolnav](https://toolnav.io/news/2026-05-18-upwork-2026-ai-skills-demand-freelancers/), [indiehackers](https://www.indiehackers.com/post/ai-side-hustles-2026-what-upwork-and-fiverrs-own-data-says-about-ai-freelancing-4Je4b0lytdmiuB1BOAZB)
- Fiverr Business Trends Index : recherches « AI UGC video ads » +265 %, « AI video ads » +63 %, montage vidéo court +27 %. Les périodes de comparaison varient selon les sources — [stealwhatworks](https://stealwhatworks.com/blogs/news/fiverr-services-growing-fastest-now)
- 1 756 offres Upwork analysées en novembre 2026 : budget fixe médian de 38 $ pour une vidéo produit IA. Les freelances qui utilisent l'IA gagneraient environ 40 % de plus de l'heure — [v4v.ai](https://v4v.ai/blog/ai-video-jobs-upwork-demand-2026/)

### Inferences
- Le coût de génération d'une pub IA (environ 1-20 $) est 10 à 100 fois plus faible qu'une vidéo UGC humaine en France (150-450 € avec droits). Mais le prix du marché freelance pour une pub IA est bas (médiane d'environ 38 $ sur Upwork, 10-60 $ sur Fiverr) : la valeur vendue tient au script, au hook et au volume de variantes, pas à la génération.
- Pour un freelance français, se positionner sur une offre hybride (stratégie et script avec 5-10 variantes IA) semble plus défendable qu'une vidéo IA à l'unité. C'est une déduction, pas un chiffre trouvé.

### Gaps
- Aucun TJM Malt trouvé pour la vidéo ou le motion design IA. Aucune donnée Malt sur la demande en « pub IA ».
- Rapports primaires d'Upwork et Fiverr non consultés (chiffres relayés par des blogs).
- Les sources de prix UGC ont un intérêt commercial (agences, plateformes, vendeurs d'outils IA).
- Pas de données indépendantes comparant les performances (ROAS, CTR) des pubs IA et humaines dans cette recherche.
