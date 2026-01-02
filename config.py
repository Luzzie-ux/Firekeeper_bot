import json
CHANNELS = {
    "logs":1440374313453617274,
    "anuncios":1437905259602251899,
    "boas-vindas":1440743534926893137,
    "geral":1437905259602251902,
    "geral 2":1437905259602251903,
    "chat-calmo":1437905259602251904,
    "media":1448976513692073994,
    "perolas":1448976711415763035,
    "regras":1437905259602251898,
    "tecnologia":1448974554222428170,
    "artes":1448974589869948991,
    "comidas":1448974682152898713,
    "pets":1448974742676574319,
    "jogos":1448974776348573790,
    "fotos":1448977170432266311

}

COLORS = { #for embed
    "success": 0x57F287,   # Discord green
    "error": 0xED4245,     # Discord red
    "warning": 0xFEE75C,   # Discord yellow
    "info": 0x5865F2,      # Discord blurple
    "kick": 0xe6714e,      # Discord orange
}

ROLES = {
    #novos membros
    "Novo membro":1442504854005350502,
    "Registrando...":1442273830117834974,
    "Não registrado":1442271923521454341,
    
    #orientação sexual e identidade de gênero
    "Heterossexual": {
        "role_id": 1442607597760024716,
        "image": "Allies.png",
        "emoji_id": 1445445951509499955
    },
    "Gay": {
        "role_id": 1442607598745424057,
        "image": "Gay.png",
        "emoji_id": 1445457031640121386
    },
    "Lésbica": {
        "role_id": 1445442385315233842,
        "image": "Lesbian.png",
        "emoji_id": 1445457099223073011
    },
    "Bissexual": {
        "role_id": 1442607599882338384,
        "image": "Bisexual.png",
        "emoji_id": 1445456509889810566
    },
    "Assexual": {
        "role_id": 1442607600821731380,
        "image": "Asexual.png",
        "emoji_id": 1445446013849702531
    },
    "Arromântico": {
        "role_id": 1442607601958391989,
        "image": "Aromantic.png",
        "emoji_id": 1445445985567510739
    },
    "Demiromântico": {
        "role_id": 1442607603392974930,
        "image": "Demiromantic.png",
        "emoji_id": 1445456959288643594
    },
    "Demissexual": {
        "role_id": 1442607604865171718,
        "image": "Demisexual.png",
        "emoji_id": 1445457007967473834
    },
    "Poliafetivo": {
        "role_id": 1442607606026731642,
        "image": "Polysexuality.png",
        "emoji_id": 1445457199118684170
    },    
    "Panssexual": {
        "role_id": 1445442928607625266,
        "image": "Pansexual.png",
        "emoji_id": 1445457175303684197
    },
    "Questionando": {
        "role_id": 1442607618718826598,
        "image": "Queer.png",
        "emoji_id": 1445457256375386273
    },
    "Prefiro não dizer": {
        "role_id": 1442607619729784873,
        "image": "Queer.png",
        "emoji_id": 1445457256375386273
    },
    "Feminino": {
        "role_id": 1442607609936084994,
        "image": "agnes_horsion.png",
        "emoji_id": 1456347513677414451
    },
    "Masculino": {
        "role_id": 1442607611605155920,
        "image": "stay_gold.png",
        "emoji_id": 1456346864134914118
    },
    "Trans": {
        "role_id": 1445442975059546192,
        "image": "Transgender.png",
        "emoji_id": 1445457280081592472
    },
    "Não-binário": {
        "role_id": 1442607612775501904,
        "image": "Nonbinary.png",
        "emoji_id": 1445457127136034906
    },
    "Gênero fluido": {
        "role_id": 1442607613782003844,
        "image": "Genderfluidity.png",
        "emoji_id": 1445457055111577794
    },
    "Agênero": {
        "role_id": 1442607615099142316,
        "image": "Agender.png",
        "emoji_id": 1445445914872385566
    },
    "Bigênero": {
        "role_id": 1442607616306970715,
        "image": "Bigener.png",
        "emoji_id": 1445446036477968517
    },
    "Pangênero": {
        "role_id": 1442607617556877433,
        "image": "Pangener.png",
        "emoji_id": 1445457150838313150
    },
    
    #idades
    "13-14": 1442607621747118180,
    "15-17": 1442607623252738220,
    "18-24": 1442607624293056593,
    "25+": 1442607625597620345,
    
    #interesses
    "Not\u00edcias": 1442607627296182406,
    "Atualiza\u00e7\u00f5es Server": 1442607628525113384,
    "Eventos": 1442607629569495231,
    "Games": 1442607630383054861,
    "Sorteios": 1442607631897198751,
    "Parcerias": 1442607632748908587,
    "Lives": 1442607634283888690,
    "Estudos": 1442607635437195537,
    "Artes & Cria\u00e7\u00e3o": 1442607636326645884,
    
    #regiões
    "Am\u00e9rica do Norte": 1442607637677211900,
    "Am\u00e9rica Latina": 1442607639908450304,
    "Europa": 1442607640998969515,
    "\u00c1sia": 1442607644174192801,
    "\u00c1frica": 1442607645201662225,
    "Oceania": 1442607646376067145,
    
    #cargos especiais
    "Desenvolvedor(a)": 1442607647609061640,
    "Helper / Suporte": 1442607648162709739, 
    "Temp Admin": 1442574860986355833,
    "Construtor(a) de Bots": 1442607649417068556,
    "Designer": 1442607650532757695,
    "Gerente de Eventos": 1442607651547648023,
    "Bot": 1445093497886478438,
    "Mod team":1441100468314181857
}

# ============================
# FORBIDDEN WORDS - Load from JSON
# ============================
def load_forbidden_words():
    """Load forbidden words from JSON file"""
    try:
        with open('en.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data['forbidden_words']
    except FileNotFoundError:
        print("⚠️ forbidden_words.json not found! Using empty list.")
        return []
    except Exception as e:
        print(f"⚠️ Error loading forbidden_words.json: {e}")
        return []

FORBIDDEN_WORDS = load_forbidden_words()

# ============================
# BLACKLISTED URLS
# ============================
# These URLs will be blocked and can result in message deletion/warnings
BLACKLISTED_URLS = {
    # Discord scam/phishing sites
    r'https?://(www\.)?(discord|discrod|discordapp|dlscord|discor|discordgift|discordnitro)[\w-]*\.(gift|com|net|org|ru|xyz|gg|link|click|tk|ml|ga|cf|gq)',
    
    # Common scam TLDs
    r'https?://[^\s]+\.(tk|ml|ga|cf|gq|buzz|loan|top|xyz|club|work|date|review|faith|stream|download|trade|webcam|party|science|cricket|accountant|racing|win)',
    
    # IP addresses (often used for malicious purposes)
    r'https?://\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}[^\s]*',
    
    # URL shorteners (can hide malicious links)
    r'https?://(bit\.ly|tinyurl\.com|goo\.gl|ow\.ly|short\.io|cutt\.ly|rebrand\.ly|t\.co)[^\s]*',
    
    # Free Nitro scams
    r'https?://[^\s]*(free-?nitro|nitro-?free|discord-?gift|steam-?nitro|get-?nitro)[^\s]*',
    
    # NSFW/Adult content domains
    r'https?://[^\s]*(porn|xxx|sex|adult|nsfw)[^\s]*\.(com|net|org|tv|xxx)',
    
    # Gambling/casino sites
    r'https?://[^\s]*(casino|bet|gambling|poker|slots)[^\s]*',
    
    # Grabify and IP loggers
    r'https?://(grabify\.link|bmwforum\.co|leancoding\.co|spottyfly\.com|stopify\.co|yoütu\.be|discörd\.com)[^\s]*',
    
    # Suspicious subdomains
    r'https?://[^\s]*(login|verify|secure|account|update|confirm)[^\s]*\.(tk|ml|ga|cf|gq|xyz)[^\s]*',
}

# ============================
# WHITELISTED URLS
# ============================
# These URLs are considered safe and will bypass filters
WHITELISTED_URLS = {
    # Discord official domains
    r'https?://(www\.)?(discord\.com|discord\.gg|discordapp\.com|discord\.new)[^\s]*',
    r'https?://cdn\.discordapp\.com[^\s]*',
    r'https?://media\.discordapp\.net[^\s]*',
    
    # Social Media platforms
    r'https?://(www\.)?(twitter\.com|x\.com)[^\s]*',
    r'https?://(www\.)?instagram\.com[^\s]*',
    r'https?://(www\.)?facebook\.com[^\s]*',
    r'https?://(www\.)?reddit\.com[^\s]*',
    r'https?://(www\.)?tiktok\.com[^\s]*',
    r'https?://(www\.)?linkedin\.com[^\s]*',
    r'https?://(www\.)?pinterest\.com[^\s]*',
    
    # Video platforms
    r'https?://(www\.)?(youtube\.com|youtu\.be)[^\s]*',
    r'https?://(www\.)?vimeo\.com[^\s]*',
    r'https?://(www\.)?twitch\.tv[^\s]*',
    r'https?://(www\.)?dailymotion\.com[^\s]*',
    
    # Image/Media hosting
    r'https?://(i\.)?imgur\.com[^\s]*',
    r'https?://tenor\.com[^\s]*',
    r'https?://giphy\.com[^\s]*',
    r'https?://gfycat\.com[^\s]*',
    r'https?://(www\.)?deviantart\.com[^\s]*',
    r'https?://artstation\.com[^\s]*',
    
    # Gaming platforms
    r'https?://(www\.)?steam(community|powered)?\.com[^\s]*',
    r'https?://(www\.)?epicgames\.com[^\s]*',
    r'https?://(www\.)?riotgames\.com[^\s]*',
    r'https?://(www\.)?minecraft\.net[^\s]*',
    r'https?://(www\.)?battlenet\.com[^\s]*',
    
    # Development & Code
    r'https?://(www\.)?github\.com[^\s]*',
    r'https?://(www\.)?gitlab\.com[^\s]*',
    r'https?://(www\.)?stackoverflow\.com[^\s]*',
    r'https?://(www\.)?stackexchange\.com[^\s]*',
    r'https?://(www\.)?codepen\.io[^\s]*',
    r'https?://(www\.)?repl\.it[^\s]*',
    
    # Documentation & Learning
    r'https?://(www\.)?wikipedia\.org[^\s]*',
    r'https?://docs\.(python|microsoft|oracle|mozilla|djangoproject)\..*[^\s]*',
    r'https?://(www\.)?w3schools\.com[^\s]*',
    r'https?://(www\.)?mdn\.mozilla\.org[^\s]*',
    
    # Cloud storage
    r'https?://(www\.)?dropbox\.com[^\s]*',
    r'https?://drive\.google\.com[^\s]*',
    r'https?://onedrive\.live\.com[^\s]*',
    
    # Music platforms
    r'https?://(www\.)?spotify\.com[^\s]*',
    r'https?://(www\.)?soundcloud\.com[^\s]*',
    r'https?://music\.(apple|youtube)\.com[^\s]*',
    
    # News & Media
    r'https?://(www\.)?(bbc\.com|cnn\.com|nytimes\.com|theguardian\.com)[^\s]*',
    
    # Google services
    r'https?://(www\.)?google\.(com|pt|br|co\.uk)[^\s]*',
    r'https?://maps\.google\.[^\s]*',
    r'https?://translate\.google\.[^\s]*',
    
    # Other trusted domains
    r'https?://(www\.)?wikipedia\.org[^\s]*',
    r'https?://(www\.)?amazon\.(com|pt|br|co\.uk)[^\s]*',
}
REACTION_ROLE_MESSAGE_ID = 1456364721916874878
