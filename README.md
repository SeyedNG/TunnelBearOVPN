<div align="center">

# 🐻 TunnelBear OpenVPN Config Builder

**Build ready-to-import OpenVPN configs for TunnelBear, right in your browser.**

🌐 English &nbsp;|&nbsp; [🇮🇷 فارسی](README.fa.md)

<br>

<a href="https://seyedng.github.io/TunnelBearOVPN">
  <img src="https://img.shields.io/badge/%F0%9F%9A%80%20Open%20the%20Web%20App-seyedng.github.io%2FTunnelBearOVPN-e8a200?style=for-the-badge&labelColor=1d2330" alt="Open the Web App" height="48">
</a>

<br><br>

![Runs in browser](https://img.shields.io/badge/runs%20in-your%20browser-1f9d3f?style=flat-square)
![No server](https://img.shields.io/badge/server-none-1f9d3f?style=flat-square)
![Auto update](https://img.shields.io/badge/configs-auto%20updated%20monthly-e8a200?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)

</div>

---

## ✨ What is this?

TunnelBear publishes generic `.ovpn` files that don't contain your login. This tool takes your TunnelBear **username and password**, embeds them (and the CA certificate) into every config, and gives you a single **ZIP** you can import into any OpenVPN-compatible client.

- 🌍 **47 locations**, each file named with its country flag (e.g. `TunnelBear Germany 🇩🇪.ovpn`)
- 🔒 **100% client-side** – your credentials never leave your browser and are never stored
- 🔄 **Auto-updated** – a GitHub Action refreshes the base configs every month
- 🌗 Light / dark theme, 🇮🇷 Persian & 🇬🇧 English interface

## 🚀 How to use

1. **Sign up** on the [TunnelBear website](https://www.tunnelbear.com) with your email.
   To raise the monthly data limit to **100 GB**, create the account while using an **Iranian IP** (you can use [Cloudflare WARP](https://t.me/WarpNG)).
2. **Open the [web app](https://seyedng.github.io/TunnelBearOVPN)**, enter your username (email) and password, then tap **Build & download zip**.
3. **Import the ZIP** into any OpenVPN-capable client. A recommended one is [ZedSecure](https://github.com/CluvexStudio/ZedSecure).

> [!NOTE]
> Whether you can connect depends heavily on how strongly your internet is filtered.

## 🔐 Privacy

Everything is processed locally with [JSZip](https://stuk.github.io/jszip/). There is no backend, no analytics and no request that carries your username or password. You can verify this in `index.html`.

## 🛠️ How it works

```
data/openvpn.zip  ──►  browser (JSZip)  ──►  inject <auth-user-pass> + <ca>  ──►  tunnelbear-ovpn.zip
```

1. The page downloads `data/openvpn.zip` from this repository.
2. For every `.ovpn` file it inlines the CA certificate and your credentials.
3. It renames each file with the country flag and offers the new ZIP for download.

## ♻️ Auto-update (GitHub Actions)

The workflow [`update-zip.yml`](.github/workflows/update-zip.yml) runs on the 1st of every month (and can be triggered manually). It downloads the latest zip, validates it, replaces `data/openvpn.zip` and writes the date to `data/meta.json`.

To use it in your own fork, add a repository variable **`ZIP_URL`** (*Settings → Secrets and variables → Actions → Variables*) pointing to the source zip.

## 📁 Project structure

```
.
├── index.html            # the whole web app (UI + logic)
├── jszip.min.js          # ZIP library
├── data/
│   ├── openvpn.zip       # base configs + CA certificate
│   └── meta.json         # last update date
└── .github/workflows/
    └── update-zip.yml    # monthly updater
```

## 🌍 Locations

🇦🇷 Argentina · 🇦🇺 Australia · 🇦🇹 Austria · 🇧🇪 Belgium · 🇧🇷 Brazil · 🇧🇬 Bulgaria · 🇨🇦 Canada · 🇨🇱 Chile · 🇨🇴 Colombia · 🇨🇾 Cyprus · 🇨🇿 Czech Republic · 🇩🇰 Denmark · 🇫🇮 Finland · 🇫🇷 France · 🇩🇪 Germany · 🇬🇷 Greece · 🇭🇺 Hungary · 🇮🇪 Ireland · 🇮🇹 Italy · 🇯🇵 Japan · 🇰🇪 Kenya · 🇱🇻 Latvia · 🇱🇹 Lithuania · 🇲🇾 Malaysia · 🇲🇽 Mexico · 🇲🇩 Moldova · 🇳🇱 Netherlands · 🇳🇿 New Zealand · 🇳🇬 Nigeria · 🇳🇴 Norway · 🇵🇪 Peru · 🇵🇱 Poland · 🇵🇹 Portugal · 🇷🇴 Romania · 🇷🇸 Serbia · 🇸🇬 Singapore · 🇸🇮 Slovenia · 🇿🇦 South Africa · 🇰🇷 South Korea · 🇪🇸 Spain · 🇸🇪 Sweden · 🇨🇭 Switzerland · 🇹🇼 Taiwan · 🇬🇧 United Kingdom · 🇺🇸 United States (Central / East / West)

## 📜 License

Released under the [MIT License](LICENSE).

<div align="center">

<br>

**Woman · Life · Freedom**

🇮🇷 *Zan · Zendegi · Azadi*

</div>
