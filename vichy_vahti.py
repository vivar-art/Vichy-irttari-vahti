        kaikki.extend(hae_s_ryhma(kategoria, sanat))
        kaikki.extend(hae_tokmanni(kategoria, sanat))
        kaikki.extend(hae_lidl(kategoria, sanat))

    uniikit = []
    nahdyt = set()
    for item in kaikki:
        avain = (item["ketju"], item["tuote"], item["kauppa"])
        if avain not in nahdyt:
            nahdyt.add(avain)
            uniikit.append(item)

    data = {
        "paivitetty": datetime.now().strftime("%d.%m.%Y klo %H:%M"),
        "tarjoukset": uniikit
    }
    with open("tarjoukset.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, 
