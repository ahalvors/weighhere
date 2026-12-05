#!/usr/bin/env python3
"""Generate WeighHere static pages from data/stations.json."""
from __future__ import annotations

import json
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / "data/stations.json").read_text())
STATIONS = DATA["stations"]
CHECKED = DATA["generated"]  # 2026-10-11
CHECKED_HUMAN = "4 Dec 2026"

NAV = [
    ("/los-angeles/", "LA County", "la"),
    ("/orange-county/", "Orange County", "oc"),
    ("/inland-empire/", "Inland Empire", "ie"),
    ("/i-15/", "I-15 / High Desert", "i15"),
    ("/coachella/", "Coachella Valley / I-10", "coa"),
    ("/ontario/", "Ontario / I-10 West", "ont"),
    ("/imperial/", "Imperial / Hwy 86", "imp"),
    ("/antelope-valley/", "Antelope Valley", "av"),
    ("/mojave/", "Mojave / Hwy 58", "moj"),
    ("/san-diego/", "San Diego County", "sd"),
    ("/phoenix/", "Phoenix metro", "phx"),
    ("/casa-grande-eloy/", "Casa Grande / Eloy / I-10", "cge"),
    ("/gila-bend-yuma/", "Gila Bend / Yuma / I-8", "gby"),
    ("/quartzsite-ehrenberg/", "Quartzsite / Ehrenberg / I-10", "qe"),
    ("/kingman/", "Kingman / I-40", "kng"),
    ("/tucson-benson/", "Tucson / Benson / I-10", "tb"),
    ("/flagstaff-winslow/", "Flagstaff / Winslow / I-40", "fw"),
    ("/gallup-milan/", "Gallup / Jamestown / Milan / I-40 (NM)", "gml"),
    ("/albuquerque/", "Albuquerque / I-40 · I-25 (NM)", "abq"),
    ("/moriarty-santa-rosa/", "Moriarty / Santa Rosa / I-40 (NM)", "msr"),
    ("/tucumcari-glenrio/", "Tucumcari / Glenrio / I-40 (NM)", "tg"),
    ("/belen-truth-or-consequences/", "Belen / Truth or Consequences / I-25 (NM)", "btc"),
    ("/clovis-hobbs-eunice/", "Clovis / Hobbs / Eunice (eastern NM)", "che"),
    ("/las-cruces-deming-lordsburg/", "Las Cruces / Deming / Lordsburg / I-10 (NM)", "lcdl"),
    ("/el-paso-santa-teresa/", "El Paso / Anthony / Santa Teresa / I-10 (TX · NM)", "eps"),
    ("/amarillo/", "Amarillo / I-40 (TX)", "ama"),
    ("/van-horn-fort-stockton-pecos/", "Van Horn / Fort Stockton / Pecos (TX)", "vfp"),
    ("/odessa-midland-big-spring/", "Monahans / Odessa / Midland / Big Spring (TX)", "omb"),
    ("/sweetwater-abilene-cisco/", "Sweetwater / Abilene / Cisco (TX)", "sac"),
    ("/weatherford-fort-worth/", "Weatherford / Fort Worth west (TX)", "wfw"),
    ("/vega-dumas-dalhart/", "Vega / Dumas / Dalhart (TX Panhandle)", "vdd"),
    ("/childress-wichita-falls/", "Childress / Quanah / Vernon / Wichita Falls (TX)", "cwf"),
    ("/decatur-rhome-bridgeport/", "Decatur / Rhome / Bridgeport (TX)", "drb"),
    ("/fort-worth-denton/", "Fort Worth / Denton / I-35W (TX)", "fwd"),
    ("/hillsboro-waco/", "Hillsboro / Waco / Troy / I-35 (TX)", "hwt"),
    ("/south-dallas-ellis-county/", "South Dallas / Red Oak / Italy (TX)", "sde"),
    ("/rockwall-terrell-van/", "Rockwall / Terrell / Canton / Van (TX)", "rtv"),
    ("/corsicana-buffalo-huntsville/", "Corsicana / Fairfield / Buffalo / Huntsville (TX)", "cbh"),
    ("/temple-belton-jarrell/", "Temple / Belton / Jarrell (TX)", "tbj"),
    ("/sulphur-springs-texarkana/", "Caddo Mills / Sulphur Springs / Texarkana (TX)", "sst"),
    ("/tyler-winona/", "Lindale / Tyler / Winona (TX)", "tyw"),
    ("/shreveport-bossier-minden/", "Shreveport / Bossier / Minden (LA)", "sbm"),
    ("/monroe-rayville-tallulah/", "West Monroe / Monroe / Tallulah (LA)", "mrt"),
    ("/boyce-opelousas-lafayette/", "Boyce / Bunkie / Opelousas / Lafayette (LA)", "bol"),
    ("/lake-charles-vinton-egan/", "Vinton / Lake Charles / Iowa / Egan (LA)", "lce"),
    ("/baton-rouge-hammond-slidell/", "Port Allen / Baton Rouge / Hammond / Slidell (LA)", "bhs"),
    ("/gulfport-biloxi-moss-point/", "Picayune / Gulfport / Biloxi / Moss Point (MS)", "gbm"),
    ("/vicksburg-jackson-canton/", "Vicksburg / Jackson / Pearl / Canton (MS)", "vjc"),
    ("/meridian-toomsuba-sandersville/", "Meridian / Toomsuba / Sandersville (MS)", "mts"),
    ("/olive-branch-new-albany-tupelo/", "Olive Branch / New Albany / Tupelo (MS)", "obt"),
    ("/batesville-winona-indianola/", "Batesville / Winona / Indianola (MS)", "bwi"),
    ("/eutaw-tuscaloosa-birmingham/", "Eutaw / Tuscaloosa / Birmingham (AL)", "etb"),
    ("/hamilton-winfield-jasper/", "Hamilton / Winfield / Jasper (AL)", "hwj"),
    ("/moody-lincoln-heflin/", "Moody / Lincoln / Heflin / Gadsden (AL)", "mlh"),
    ("/cullman-falkville-decatur/", "Cullman / Falkville / Decatur / Tuscumbia (AL)", "cfd"),
    ("/clanton-montgomery-shorter/", "Clanton / Montgomery / Shorter / Auburn (AL)", "cms"),
    ("/mobile-theodore-robertsdale/", "Mobile / Theodore / Robertsdale / Evergreen (AL)", "mtr"),
    ("/ozark-dothan/", "Ozark / Dothan / Wiregrass (AL)", "ozd"),
    ("/mayer/", "Mayer / Cordes Lakes / I-17", "myr"),
    ("/white-hills/", "White Hills / Henderson / US-93", "wh"),
    ("/lake-havasu/", "Lake Havasu / I-40 Exit 9", "lh"),
    ("/las-vegas/", "Las Vegas / I-15", "lv"),
    ("/reno-sparks/", "Reno / Sparks / Fernley / I-80", "rno"),
    ("/elko-winnemucca/", "Winnemucca / Elko / Wells / I-80", "elk"),
    ("/st-george-cedar-city/", "St. George / Cedar City / I-15", "sgc"),
    ("/fillmore-nephi/", "Fillmore / Nephi / I-15", "fn"),
    ("/springville-salt-lake/", "Springville / Salt Lake / I-15", "ssl"),
    ("/brigham-ogden/", "Brigham / Ogden / I-15", "bo"),
    ("/mccammon-idaho-falls/", "McCammon / Idaho Falls / I-15", "mif"),
    ("/boise-treasure-valley/", "Boise / Treasure Valley / I-84", "btv"),
    ("/twin-falls-burley/", "Twin Falls / Burley / I-84", "tfb"),
    ("/spokane-post-falls/", "Spokane / Post Falls / I-90", "spk"),
    ("/north-bend-ellensburg/", "North Bend / Ellensburg / I-90", "nbe"),
    ("/moses-lake-ritzville/", "Moses Lake / Ritzville / I-90", "mlr"),
    ("/pasco-prosser/", "Pasco / Prosser / Tri-Cities", "tcp"),
    ("/portland-troutdale/", "Portland / Troutdale / Aurora", "pdx"),
    ("/eugene-albany-roseburg/", "Albany / Eugene / Roseburg / I-5", "ear"),
    ("/ontario-baker-city/", "Ontario / Baker City / I-84", "obc"),
    ("/madras-klamath-falls/", "Madras / Klamath Falls / US-97", "mkf"),
    ("/biggs-boardman-stanfield/", "Biggs / Boardman / Stanfield / I-84", "bbs"),
    ("/medford-central-point/", "Medford / Central Point / I-5", "mcp"),
    ("/sacramento/", "Sacramento approaches", "sac"),
    ("/grapevine/", "Grapevine / I-5 mid-CA", "gv"),
    ("/highway-99/", "Hwy 99 / Stockton", "h99"),
    ("/madera/", "Madera / Hwy 99", "mad"),
    ("/tulare/", "Tulare / Hwy 99", "tul"),
    ("/bakersfield/", "Bakersfield / Hwy 99", "bak"),
    ("/fresno/", "Fresno / Hwy 99 · I-5", "fre"),
    ("/merced/", "Merced / Hwy 99", "mer"),
    ("/salinas/", "Salinas / US-101", "sal"),
    ("/weed-yreka/", "Weed / Yreka / I-5", "wy"),
    ("/corning-orland/", "Corning / Orland / I-5", "co"),
    ("/buttonwillow-lost-hills/", "Buttonwillow / Lost Hills / I-5", "blh"),
    ("/wheeler-ridge/", "Wheeler Ridge / I-5", "wr"),
    ("/santa-nella/", "Santa Nella / I-5", "sn"),
    ("/central-valley/", "Central Valley", "cv"),
    ("/how-to-weigh-an-rv/", "Weigh an RV", "rv"),
    ("/ppm-dity-southern-california/", "PPM / DITY", "ppm"),
    ("/horse-trailer/", "Horse trailer", "horse"),
    ("/dump-trailer/", "Dump trailer", "dump"),
    ("/cat-2000-lb-minimum/", "2,000 lb minimum", "catmin"),
    ("/public-scale-vs-weigh-station/", "Scale vs weigh station", "vs"),
    ("/about.html", "About", "about"),
    ("/privacy.html", "Privacy", "privacy"),
    ("/contact.html", "Contact", "contact"),
    ("/disclosure.html", "Affiliate Disclosure", "disclosure"),
]


def e(s):
    return html.escape("" if s is None else str(s), quote=True)


def maps_url(st):
    q = f"{st['address']}, {st['city']}, {st['state']} {st.get('zip') or ''}"
    return "https://maps.google.com/?q=" + html.escape(q, quote=True).replace(" ", "+")


def badge_type(st):
    t = st["type"]
    labels = {
        "dedicated_public": ("Dedicated public", "badge-ok"),
        "cat": ("CAT Scale", "badge-cat"),
        "truck_stop": ("Truck stop", "badge"),
        "landfill": ("Landfill / waste", "badge-call"),
        "quarry": ("Quarry / materials", "badge-call"),
        "industrial": ("Industrial / plant", "badge-call"),
        "recycling": ("Recycling / scrap", "badge-call"),
        "mill": ("Mill / grain", "badge-call"),
        "enforcement": ("Enforcement — do not go", "badge-warn"),
    }
    label, cls = labels.get(t, (t, "badge"))
    return f'<span class="badge {cls}">{e(label)}</span>'


def cert_label(v):
    return {"yes": "Likely (licensed weighmaster list / CAT)", "no": "No — not a ticket scale", "maybe": "Only if they accept you", "unknown": "Unknown"}.get(v, v)


def header(current, rel, title, description, extra_head=""):
    nav_items = []
    for href, label, key in NAV:
        cur = ' aria-current="page"' if key == current else ""
        nav_items.append(f'<li><a href="{e(href)}"{cur}>{e(label)}</a></li>')
    leaflet = ""
    if extra_head:
        leaflet = extra_head
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="theme-color" content="#14532d">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
<link rel="icon" href="/favicon-16.png" type="image/png" sizes="16x16">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="{rel}css/site.css">
{leaflet}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="mast">
  <div class="wrap mast-inner">
    <a class="brand" href="/"><img class="brand-logo" src="/img/weighhere-logo.svg" alt="WeighHere" width="173" height="44"><span>Public scales for U-Hauls, RVs, horse trailers, and PPM loads</span></a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">All areas &amp; guides</button>
    <nav class="site-nav" id="site-nav">
      <ul>
        {''.join(nav_items)}
      </ul>
    </nav>
  </div>
</header>
<div class="stripe"><div class="wrap">Call ahead. Hours, fees, and walk-up rules change. WeighHere is not CDFA, CAT, or CHP.</div></div>
"""


SIGNUP_BOX = """
<section class="signup" aria-labelledby="signup-h">
  <div class="wrap">
    <form name="newsletter" method="POST" action="/thanks/" data-netlify="true" netlify-honeypot="bot-field" class="signup-form">
      <input type="hidden" name="form-name" value="newsletter">
      <p class="hp" hidden><label>Leave this empty: <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
      <h2 id="signup-h">Free PPM weigh-day checklist</h2>
      <p class="signup-sub">Get the one-page empty/full weight-ticket checklist for a military PPM or U-Haul move.</p>
      <div class="signup-row">
        <label for="signup-email" class="sr-only">Email address</label>
        <input id="signup-email" type="email" name="email" required autocomplete="email" placeholder="you@example.com">
        <button type="submit">Send me the checklist</button>
      </div>
      <p class="signup-fine">We&rsquo;ll email occasional scale and moving tips. Unsubscribe anytime. <a href="/privacy.html#email">Privacy</a></p>
    </form>
  </div>
</section>
"""


def footer(rel="."):
    return SIGNUP_BOX + f"""
<footer class="site">
  <div class="wrap">
    <nav aria-label="Footer">
      <ul>
        <li><a href="/">LA County</a></li>
        <li><a href="/orange-county/">Orange County</a></li>
        <li><a href="/inland-empire/">Inland Empire</a></li>
        <li><a href="/i-15/">I-15 / High Desert</a></li>
        <li><a href="/coachella/">Coachella Valley / I-10</a></li>
        <li><a href="/ontario/">Ontario / I-10 West</a></li>
        <li><a href="/imperial/">Imperial / Hwy 86</a></li>
        <li><a href="/antelope-valley/">Antelope Valley</a></li>
        <li><a href="/mojave/">Mojave / Hwy 58</a></li>
        <li><a href="/san-diego/">San Diego County</a></li>
        <li><a href="/phoenix/">Phoenix metro</a></li>
        <li><a href="/casa-grande-eloy/">Casa Grande / Eloy / I-10</a></li>
        <li><a href="/gila-bend-yuma/">Gila Bend / Yuma / I-8</a></li>
        <li><a href="/quartzsite-ehrenberg/">Quartzsite / Ehrenberg / I-10</a></li>
        <li><a href="/kingman/">Kingman / I-40</a></li>
        <li><a href="/tucson-benson/">Tucson / Benson / I-10</a></li>
        <li><a href="/flagstaff-winslow/">Flagstaff / Winslow / I-40</a></li>
        <li><a href="/gallup-milan/">Gallup / Jamestown / Milan / I-40 (NM)</a></li>
        <li><a href="/albuquerque/">Albuquerque / I-40 · I-25 (NM)</a></li>
        <li><a href="/moriarty-santa-rosa/">Moriarty / Santa Rosa / I-40 (NM)</a></li>
        <li><a href="/tucumcari-glenrio/">Tucumcari / Glenrio / I-40 (NM)</a></li>
        <li><a href="/belen-truth-or-consequences/">Belen / Truth or Consequences / I-25 (NM)</a></li>
        <li><a href="/clovis-hobbs-eunice/">Clovis / Hobbs / Eunice (eastern NM)</a></li>
    <li>Texas: <a href="/el-paso-santa-teresa/">El Paso / Anthony / Santa Teresa / I-10</a> · <a href="/amarillo/">Amarillo / I-40</a> · <a href="/van-horn-fort-stockton-pecos/">Van Horn / Fort Stockton / Pecos / I-10 · I-20</a> · <a href="/odessa-midland-big-spring/">Monahans / Odessa / Midland / Big Spring / I-20</a> · <a href="/sweetwater-abilene-cisco/">Sweetwater / Abilene / Cisco / I-20</a> · <a href="/weatherford-fort-worth/">Weatherford / Fort Worth west / I-20</a> · <a href="/vega-dumas-dalhart/">Vega / Dumas / Dalhart (Panhandle)</a> · <a href="/childress-wichita-falls/">Childress / Vernon / Wichita Falls / US-287</a> · <a href="/decatur-rhome-bridgeport/">Decatur / Rhome / Bridgeport / US-287</a> · <a href="/fort-worth-denton/">Fort Worth / Denton / I-35W</a> · <a href="/hillsboro-waco/">Hillsboro / Waco / Troy / I-35</a> · <a href="/south-dallas-ellis-county/">South Dallas / Red Oak / Italy / I-35E · I-45</a> · <a href="/rockwall-terrell-van/">Rockwall / Terrell / Canton / Van / I-30 · I-20</a> · <a href="/corsicana-buffalo-huntsville/">Corsicana / Fairfield / Buffalo / Huntsville / I-45</a> · <a href="/temple-belton-jarrell/">Temple / Belton / Jarrell / I-35</a> · <a href="/sulphur-springs-texarkana/">Caddo Mills / Sulphur Springs / Texarkana / I-30</a> · <a href="/tyler-winona/">Lindale / Tyler / Winona / I-20</a></li>
    <li>Louisiana: <a href="/shreveport-bossier-minden/">Greenwood / Shreveport / Haughton / Minden / I-20 · I-49</a> · <a href="/monroe-rayville-tallulah/">West Monroe / Monroe / Rayville / Tallulah / I-20</a> · <a href="/boyce-opelousas-lafayette/">Boyce / Bunkie / Opelousas / Lafayette / I-49 · I-10</a> · <a href="/lake-charles-vinton-egan/">Vinton / Lake Charles / Iowa / Egan / I-10</a> · <a href="/baton-rouge-hammond-slidell/">Port Allen / Baton Rouge / Hammond / Slidell / I-10 · I-12</a></li>
    <li>Mississippi: <a href="/gulfport-biloxi-moss-point/">Poplarville / Picayune / Gulfport / Biloxi / Moss Point / I-59 · I-10</a> · <a href="/vicksburg-jackson-canton/">Vicksburg / Jackson / Pearl / Flowood / Canton / I-20 · I-55</a> · <a href="/meridian-toomsuba-sandersville/">Meridian / Toomsuba / Sandersville / I-20 · I-59</a> · <a href="/olive-branch-new-albany-tupelo/">Olive Branch / New Albany / Tupelo / US-78 · I-22</a> · <a href="/batesville-winona-indianola/">Batesville / Winona / Indianola / I-55 · US-82</a></li>
    <li>Alabama: <a href="/eutaw-tuscaloosa-birmingham/">Eutaw / Tuscaloosa / McCalla / Birmingham / I-20 · I-59 · I-65</a> · <a href="/hamilton-winfield-jasper/">Hamilton / Winfield / Jasper / Quinton / I-22</a> · <a href="/moody-lincoln-heflin/">Moody / Lincoln / Heflin / Gadsden / I-20 · I-59</a> · <a href="/cullman-falkville-decatur/">Cullman / Falkville / Decatur / Tuscumbia / I-65 · US-72</a> · <a href="/clanton-montgomery-shorter/">Clanton / Hope Hull / Montgomery / Shorter / I-65 · I-85</a> · <a href="/mobile-theodore-robertsdale/">Mobile / Satsuma / Theodore / Robertsdale / Evergreen / I-10 · I-65</a> · <a href="/ozark-dothan/">Ozark / Dothan / Wiregrass / US-231</a></li>
        <li><a href="/las-cruces-deming-lordsburg/">Las Cruces / Deming / Lordsburg / I-10 (NM)</a></li>
        <li><a href="/el-paso-santa-teresa/">El Paso / Anthony / Santa Teresa / I-10 (TX · NM)</a></li>
        <li><a href="/amarillo/">Amarillo / I-40 (TX)</a></li>
        <li><a href="/van-horn-fort-stockton-pecos/">Van Horn / Fort Stockton / Pecos (TX)</a></li>
        <li><a href="/odessa-midland-big-spring/">Monahans / Odessa / Midland / Big Spring (TX)</a></li>
        <li><a href="/sweetwater-abilene-cisco/">Sweetwater / Abilene / Cisco (TX)</a></li>
        <li><a href="/weatherford-fort-worth/">Weatherford / Fort Worth west (TX)</a></li>
        <li><a href="/vega-dumas-dalhart/">Vega / Dumas / Dalhart (TX Panhandle)</a></li>
        <li><a href="/childress-wichita-falls/">Childress / Quanah / Vernon / Wichita Falls (TX)</a></li>
        <li><a href="/decatur-rhome-bridgeport/">Decatur / Rhome / Bridgeport (TX)</a></li>
        <li><a href="/fort-worth-denton/">Fort Worth / Denton / I-35W (TX)</a></li>
        <li><a href="/hillsboro-waco/">Hillsboro / Waco / Troy / I-35 (TX)</a></li>
        <li><a href="/south-dallas-ellis-county/">South Dallas / Red Oak / Italy (TX)</a></li>
        <li><a href="/rockwall-terrell-van/">Rockwall / Terrell / Canton / Van (TX)</a></li>
        <li><a href="/corsicana-buffalo-huntsville/">Corsicana / Fairfield / Buffalo / Huntsville (TX)</a></li>
        <li><a href="/temple-belton-jarrell/">Temple / Belton / Jarrell (TX)</a></li>
        <li><a href="/sulphur-springs-texarkana/">Caddo Mills / Sulphur Springs / Texarkana (TX)</a></li>
        <li><a href="/tyler-winona/">Lindale / Tyler / Winona (TX)</a></li>
        <li><a href="/shreveport-bossier-minden/">Shreveport / Bossier / Minden (LA)</a></li>
        <li><a href="/monroe-rayville-tallulah/">West Monroe / Monroe / Tallulah (LA)</a></li>
        <li><a href="/boyce-opelousas-lafayette/">Boyce / Bunkie / Opelousas / Lafayette (LA)</a></li>
        <li><a href="/lake-charles-vinton-egan/">Vinton / Lake Charles / Iowa / Egan (LA)</a></li>
        <li><a href="/baton-rouge-hammond-slidell/">Port Allen / Baton Rouge / Hammond / Slidell (LA)</a></li>
        <li><a href="/gulfport-biloxi-moss-point/">Picayune / Gulfport / Biloxi / Moss Point (MS)</a></li>
        <li><a href="/vicksburg-jackson-canton/">Vicksburg / Jackson / Pearl / Canton (MS)</a></li>
        <li><a href="/meridian-toomsuba-sandersville/">Meridian / Toomsuba / Sandersville (MS)</a></li>
        <li><a href="/olive-branch-new-albany-tupelo/">Olive Branch / New Albany / Tupelo (MS)</a></li>
        <li><a href="/batesville-winona-indianola/">Batesville / Winona / Indianola (MS)</a></li>
        <li><a href="/eutaw-tuscaloosa-birmingham/">Eutaw / Tuscaloosa / Birmingham (AL)</a></li>
        <li><a href="/hamilton-winfield-jasper/">Hamilton / Winfield / Jasper (AL)</a></li>
        <li><a href="/moody-lincoln-heflin/">Moody / Lincoln / Heflin / Gadsden (AL)</a></li>
        <li><a href="/cullman-falkville-decatur/">Cullman / Falkville / Decatur / Tuscumbia (AL)</a></li>
        <li><a href="/clanton-montgomery-shorter/">Clanton / Montgomery / Shorter / Auburn (AL)</a></li>
        <li><a href="/mobile-theodore-robertsdale/">Mobile / Theodore / Robertsdale / Evergreen (AL)</a></li>
        <li><a href="/ozark-dothan/">Ozark / Dothan / Wiregrass (AL)</a></li>
        <li><a href="/mayer/">Mayer / Cordes Lakes / I-17</a></li>
        <li><a href="/white-hills/">White Hills / Henderson / US-93</a></li>
        <li><a href="/lake-havasu/">Lake Havasu / I-40 Exit 9</a></li>
        <li><a href="/las-vegas/">Las Vegas / I-15</a></li>
        <li><a href="/reno-sparks/">Reno / Sparks / Fernley / I-80</a></li>
        <li><a href="/elko-winnemucca/">Winnemucca / Elko / Wells / I-80</a></li>
        <li><a href="/st-george-cedar-city/">St. George / Cedar City / I-15</a></li>
        <li><a href="/fillmore-nephi/">Fillmore / Nephi / I-15</a></li>
        <li><a href="/springville-salt-lake/">Springville / Salt Lake / I-15</a></li>
        <li><a href="/brigham-ogden/">Brigham / Ogden / I-15</a></li>
        <li><a href="/mccammon-idaho-falls/">McCammon / Idaho Falls / I-15</a></li>
        <li><a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84</a></li>
        <li><a href="/twin-falls-burley/">Twin Falls / Burley / I-84</a></li>
        <li><a href="/spokane-post-falls/">Spokane / Post Falls / I-90</a></li>
        <li><a href="/north-bend-ellensburg/">North Bend / Ellensburg / I-90</a></li>
        <li><a href="/moses-lake-ritzville/">Moses Lake / Ritzville / I-90</a></li>
        <li><a href="/pasco-prosser/">Pasco / Prosser / Tri-Cities</a></li>
        <li><a href="/portland-troutdale/">Portland / Troutdale / Aurora</a>, <a href="/eugene-albany-roseburg/">Albany / Eugene / Roseburg / I-5</a></li>
        <li><a href="/eugene-albany-roseburg/">Albany / Eugene / Roseburg / I-5</a></li>
        <li><a href="/ontario-baker-city/">Ontario / Baker City / I-84</a></li>
        <li><a href="/madras-klamath-falls/">Madras / Klamath Falls / US-97</a></li>
        <li><a href="/biggs-boardman-stanfield/">Biggs / Boardman / Stanfield / I-84</a>, <a href="/medford-central-point/">Medford / Central Point / I-5</a></li>
        <li><a href="/medford-central-point/">Medford / Central Point / I-5</a></li>
        <li><a href="/sacramento/">Sacramento approaches</a></li>
        <li><a href="/grapevine/">Grapevine / I-5 mid-CA</a></li>
        <li><a href="/highway-99/">Hwy 99 / Stockton</a></li>
        <li><a href="/madera/">Madera / Hwy 99</a></li>
        <li><a href="/tulare/">Tulare / Hwy 99</a></li>
        <li><a href="/bakersfield/">Bakersfield / Hwy 99</a></li>
        <li><a href="/fresno/">Fresno / Hwy 99 · I-5</a></li>
        <li><a href="/merced/">Merced / Hwy 99</a></li>
        <li><a href="/salinas/">Salinas / US-101</a></li>
        <li><a href="/weed-yreka/">Weed / Yreka / I-5</a></li>
        <li><a href="/corning-orland/">Corning / Orland / I-5</a></li>
        <li><a href="/buttonwillow-lost-hills/">Buttonwillow / Lost Hills / I-5</a></li>
        <li><a href="/wheeler-ridge/">Wheeler Ridge / I-5</a></li>
        <li><a href="/santa-nella/">Santa Nella / I-5</a></li>
        <li><a href="/central-valley/">Central Valley</a></li>
        <li><a href="/how-to-weigh-an-rv/">How to weigh an RV</a></li>
        <li><a href="/guides/ppm-weight-tickets/">PPM weight tickets (U-Haul)</a></li>
        <li><a href="/guides/cat-scale-cost/">CAT Scale cost</a></li>
        <li><a href="/guides/tongue-weight/">Trailer &amp; tongue weight</a></li>
        <li><a href="/guides/uhaul-truck-weight/">U-Haul truck weights</a></li>
        <li><a href="/guides/uhaul-weigh-stations/">U-Haul &amp; weigh stations</a></li>
        <li><a href="/guides/weight-certificate/">Weight certificates</a></li>
        <li><a href="/guides/car-weight-scales/">Weigh a car or pickup</a></li>
        <li><a href="/guides/where-to-weigh-a-trailer/">Where to weigh a trailer</a></li>
        <li><a href="/ppm-dity-southern-california/">PPM / DITY</a></li>
        <li><a href="/horse-trailer/">Horse trailer</a></li>
        <li><a href="/dump-trailer/">Dump trailer / landfill</a></li>
        <li><a href="/cat-2000-lb-minimum/">CAT 2,000 lb minimum</a></li>
        <li><a href="/public-scale-vs-weigh-station/">Public scale vs weigh station</a></li>
        <li><a href="/about.html">About &amp; sources</a></li>
      </ul>
    </nav>
    <p>Independent directory compiled {CHECKED_HUMAN} from public CDFA county tables, CAT Scale public pages, operator sites, county/facility pages, ScaleRegistry, Caltrans, ADOT, and Arizona Department of Agriculture weighmaster licensing pages. Missing hours, fees, or livestock policy are left blank on purpose. CDFA’s own disclaimer: the Division makes no claims, promises, or guarantees about the absolute accuracy, completeness, or adequacy of the information on its public-scales list.</p>
    <p>This site does not give legal advice about overweight citations, who must stop at an open CHP scale, or PPM claim reimbursement. Confirm with the scale, your Transportation Office, or CHP Commercial Vehicle Section as needed.</p>
    <p>&copy; {CHECKED[:4]} WeighHere · <a href="/about.html">How we compile listings</a> · <a href="/privacy.html">Privacy</a> · <a href="/contact.html">Contact</a> · <a href="/disclosure.html">Affiliate Disclosure</a></p>
  </div>
</footer>
<script src="{rel}js/site.js"></script>
<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "43fa83f1a27d4fcea9b7fb6fcc8fbfa9"}}'></script>
</body>
</html>
"""


def card(st):
    phone = ""
    if st.get("phone"):
        tel = "".join(ch for ch in st["phone"] if ch.isdigit())
        phone = f'<p class="phone"><a href="tel:+1{tel}">{e(st["phone"])}</a></p>'
    hours = st.get("hours_notes") or "Hours not verified — call."
    live = "Unknown — we do not invent livestock policy."
    h24 = {
        "unknown": "Unknown",
        "store_listed_24h": "Travel center listed 24h; confirm scale staffing",
        "no": "No",
        "yes": "Yes",
    }.get(st.get("hours_24h"), st.get("hours_24h") or "Unknown")
    ticket = cert_label(st.get("certified_ticket_likely"))
    src_name = st.get("source_name") or "Source"
    src = st.get("source_url") or "#"
    op = ""
    if st.get("operator_url"):
        op = f' · <a href="{e(st["operator_url"])}">Operator page</a>'
    zipc = st.get("zip") or ""
    addr = f"{st['address']}, {st['city']}, {st['state']} {zipc}".strip()
    rig = " ".join(st.get("rig") or [])
    call = '<span class="badge badge-call">Call first</span>' if st.get("call_first") else '<span class="badge badge-ok">Walk-up more likely</span>'
    extra_badge = '<span class="badge">Not a DOT station</span>'
    if st.get("do_not_go"):
        call = '<span class="badge badge-warn">Do not go for a ticket</span>'
        extra_badge = '<span class="badge badge-warn">CHP enforcement — not a ticket window</span>'
    return f"""
<article class="card" data-rig="{e(rig)}" data-type="{e(st['type'])}" id="{e(st['id'])}">
  <div class="badges">{badge_type(st)}{call}{extra_badge}</div>
  <h3>{e(st['name'])}</h3>
  <p class="addr">{e(addr)} · <a href="{maps_url(st)}">Map</a></p>
  {phone}
  <dl>
    <dt>Certified ticket</dt><dd>{e(ticket)}</dd>
    <dt>Livestock</dt><dd>{e(live)}</dd>
    <dt>24-hour</dt><dd>{e(h24)}</dd>
    <dt>Hours / access</dt><dd>{e(hours)}</dd>
  </dl>
  <p>{e(st.get('notes') or '')}</p>
  <p class="src">Source: <a href="{e(src)}">{e(src_name)}</a>{op} · Last checked {e(st.get('last_checked'))}</p>
</article>
"""


def compact_row(st):
    phone = e(st.get("phone") or "—")
    zipc = st.get("zip") or ""
    return f"""<tr data-rig="dump" id="{e(st['id'])}">
  <td><strong>{e(st['name'])}</strong><br>{e(st['address'])}, {e(st['city'])} {e(zipc)}</td>
  <td>{phone}</td>
  <td>{e(st['type'].replace('_',' '))}</td>
  <td>Call first</td>
</tr>"""


def map_script(stations):
    pts = []
    for s in stations:
        if s.get("lat") is None or s.get("lng") is None:
            continue
        pts.append({
            "name": s["name"],
            "city": s["city"],
            "type": s["type"] if s["type"] != "enforcement" else "enforcement",
            "lat": s["lat"],
            "lng": s["lng"],
        })
    return "<script>window.WEIGHHERE_POINTS = " + json.dumps(pts) + ";</script>\n"


LEAFLET = """<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=" crossorigin="">
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=" crossorigin=""></script>
"""


def filters():
    return """
<div class="filters" data-filters>
  <button type="button" data-filter="all" aria-pressed="true">All listed</button>
  <button type="button" data-filter="uhaul">U-Haul / moving truck</button>
  <button type="button" data-filter="rv">RV / fifth-wheel</button>
  <button type="button" data-filter="horse">Horse trailer</button>
  <button type="button" data-filter="ppm">PPM / DITY</button>
  <button type="button" data-filter="car">Car / light trailer (under 2,000 lb)</button>
  <button type="button" data-filter="dump">Dump / boat trailer</button>
</div>
<p class="notice-small">Filters hide cards, not industrial rows. CAT will not weigh under 2,000 lb — use a dedicated house for cars and empty utility trailers.</p>
"""


def la_body():
    la = [s for s in STATIONS if s["county"] == "los-angeles"]
    dedicated = [s for s in la if s["display_group"] == "dedicated"]
    cat = [s for s in la if s["display_group"] == "cat"]
    call = [s for s in la if s["display_group"] == "call_first"]
    enf = [s for s in la if s["display_group"] == "enforcement"]
    cards_d = "\n".join(card(s) for s in dedicated)
    cards_c = "\n".join(card(s) for s in cat)
    rows = "\n".join(compact_row(s) for s in sorted(call, key=lambda x: (x["city"], x["name"])))
    enf_html = "\n".join(card(s) for s in enf)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Los Angeles County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales that will weigh a U-Haul, RV, or horse trailer</h1>
    <p class="lede">Google mixes CAT Scales with highway cop scales. CAT is built for truckers — 2,000 lb minimum, no corner weights. CDFA publishes names and phones but not hours, fees, or whether a plant will take a walk-up. This page answers: will this scale weigh <em>your</em> rig, today, with a ticket you can actually use.</p>
    <p class="meta-line">{len(dedicated)} dedicated / walk-up-more-likely houses · {len(cat)} CAT or truck-stop scales · {len(call)} call-first industrial listings from CDFA · 1 enforcement station you should not use for a ticket.</p>
  </div>
</section>
<div class="wrap prose">
  <div class="box box-ok">
    <h2>Start here</h2>
    <p>If you need a certified weighmaster ticket for a U-Haul, RV, horse trailer, dump trailer, boat trailer, or a military PPM/DITY load, try a <strong>dedicated public scale house</strong> first. Use CAT when you want axle weights at a truck stop and your combination is over 2,000 lb. In California, go inside for a <strong>printed</strong> ticket if you need a weighmaster certificate — CAT’s Weigh My Truck PDF is not valid for that in CA.</p>
    <p class="cite">CAT how-to: <a href="https://catscale.com/how-to-weigh/">catscale.com/how-to-weigh</a> · CAT CA certificate: <a href="https://catscale.com/faqs/when-do-i-need-a-california-weighmaster-certificate/">when do I need a California Weighmaster Certificate?</a> · Official CA list: <a href="https://apps1.cdfa.ca.gov/publicscales/view.aspx?c=19">CDFA Los Angeles County</a></p>
  </div>
  {filters()}
  <div id="map" role="region" aria-label="Map of listed Los Angeles County scales"></div>
  <p class="notice-small">Map uses OpenStreetMap. Green = dedicated public. Gold = CAT. Blue = truck stop. Brown/gray = call-first plant. Red = enforcement. A list is the source of truth if the map fails to load.</p>

  <div data-filter-section>
  <h2 class="section-h" id="dedicated">Dedicated public scale houses</h2>
  <p class="section-note">These are the places civilians actually get a ticket. Call anyway — a scale house can close a lane or turn away a livestock trailer without updating the internet.</p>
  <div class="cards two">{cards_d}</div>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale and truck-stop scales</h2>
  <p class="section-note">CAT is the national certified truck-stop network. We list only LA County CAT/truck-stop sites that appear on CDFA or that we verified on the operator’s own location page — not CAT’s full national list. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops. 2,000 lb floor. No corner weights. Do not unload horses at a Pilot.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="call-first">Call first — plants, quarries, scrap, landfills</h2>
  <p class="section-note">CDFA’s public-scales list is privately owned facilities that <em>offer truck-weighing services</em>. That includes chemical plants, rock companies, and scrap yards. Many will not weigh a walk-up U-Haul. We are not inventing “livestock OK” or hours for these. If you have a dump trailer and a landfill scale is your only option, call and ask whether they issue a weighmaster certificate to the public.</p>
  <table class="compact">
    <caption>CDFA Los Angeles listings that look like plant / yard traffic</caption>
    <thead><tr><th>Place</th><th>Phone</th><th>Type</th><th>Walk-up</th></tr></thead>
    <tbody>{rows}</tbody>
  </table>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>The I-405 Carson weigh station is a CHP commercial vehicle enforcement facility. It is not a public scale. ScaleRegistry lists it under “not public — listed so you do not drive to them.” You will not buy a certified ticket for a move, an RV, or a horse trailer here.</p>
    {enf_html}
    <p class="cite">Sources: <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry</a> · <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/horse-trailer/">Horse trailer: CAT vs mill vs landfill</a></li>
      <li><a href="/dump-trailer/">Dump trailer &amp; landfill scales</a></li>
      <li><a href="/cat-2000-lb-minimum/">What CAT’s 2,000 lb minimum means</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
      <li><a href="/orange-county/">Orange County public scales</a></li>
      <li><a href="/inland-empire/">Inland Empire public scales</a></li>
      <li><a href="/san-diego/">San Diego County public scales</a></li>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(la)


def oc_body():
    oc = [s for s in STATIONS if s["county"] == "orange"]
    rows = "\n".join(compact_row(s) for s in sorted(oc, key=lambda x: (x["city"], x["name"])))
    sfs = next(s for s in STATIONS if s["id"] == "santa-fe-springs-public-scale")
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Orange County · CDFA table loaded {CHECKED_HUMAN}</p>
    <h1>Orange County public scales</h1>
    <p class="lede">CDFA’s Orange County page lists seven privately owned facilities that offer truck-weighing services. None of them read as a dedicated civilian public-scale house like Certified Scales, Rawlins, or Santa Fe Springs. Until an operator page confirms walk-up tickets, treat every OC row as call-first.</p>
    <p class="meta-line">7 CDFA Orange County listings · 0 verified dedicated public houses in-county · nearest dedicated house we list is Santa Fe Springs (Los Angeles County, 605 / Slauson).</p>
  </div>
</section>
<div class="wrap prose">
  <div class="box box-ok">
    <h2>Nearest dedicated house we actually trust for a walk-up</h2>
    <p>Santa Fe Springs Public Scale sits just over the county line and publishes walk-up hours on the operator’s page. If you are in north Orange County and need a ticket today, start there — then call.</p>
  </div>
  {card(sfs)}
  <p>For a CAT ticket, use <a href="https://catscale.com/cat-scale-locator/">CAT’s own locator</a>. We are not republishing CAT’s national list. Pilot Castaic (LA County, I-5) is the nearest CAT stop we verified on both CDFA and Pilot’s location page.</p>
  <div id="map" role="region" aria-label="Map of CDFA Orange County scale listings"></div>
  <h2 class="section-h">CDFA Orange County list (c=30)</h2>
  <p class="section-note">Pulled {CHECKED_HUMAN} from <a href="https://apps1.cdfa.ca.gov/publicscales/view.aspx?c=30">apps1.cdfa.ca.gov/publicscales/view.aspx?c=30</a>. Names, addresses, and phones are CDFA’s. Hours, fees, rig type, and walk-up policy were not on that table. We did not invent them.</p>
  <table class="compact">
    <caption>Orange County — call first / walk-up not verified</caption>
    <thead><tr><th>Place</th><th>Phone</th><th>Type</th><th>Walk-up</th></tr></thead>
    <tbody>{rows}</tbody>
  </table>
  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Whether any of these seven will weigh a U-Haul, RV, or horse trailer for a printed weighmaster certificate. CR&amp;R Stanton is a waste company with public buyback hours on their site — that is not the same as a public ticket scale. New World Van Lines, O’Neil Storage, Peter Auto Center, 941 Corporation, and Schorr Metals are industrial or company sites until proven otherwise.</p>
  </div>
  <p class="cite">CDFA disclaimer applies: the Division makes no claims about absolute accuracy of this list.</p>
</div>
</main>
""" + map_script(oc + [sfs])



def ie_body():
    ie = [s for s in STATIONS if s["county"] in ("riverside", "san-bernardino")]
    dedicated = [s for s in ie if s["display_group"] == "dedicated"]
    cat = [s for s in ie if s["display_group"] == "cat"]
    call = [s for s in ie if s["display_group"] == "call_first"]
    cards_d = "\n".join(card(s) for s in dedicated)
    cards_c = "\n".join(card(s) for s in cat)
    rows = "\n".join(compact_row(s) for s in sorted(call, key=lambda x: (x["city"], x["name"])))
    n_ie = len(ie)
    n_riv = sum(1 for s in ie if s["county"] == "riverside")
    n_sbd = sum(1 for s in ie if s["county"] == "san-bernardino")
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Inland Empire · Riverside &amp; San Bernardino · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in the Inland Empire</h1>
    <p class="lede">Colton has a ScaleRegistry public house. CDFA’s Riverside (c=33) and San Bernardino (c=36) grids both loaded this compile — Blythe Public Scales is the dedicated walk-up house on Riverside (full write-up on <a href="/coachella/">Coachella Valley / I-10</a>). New west-IE CAT cluster on operator pages: TA Ontario, Petro Ontario, Flying J #1009 Mira Loma, Pilot #1326 Colton (corridor write-up on <a href="/ontario/">Ontario / I-10 West</a>). Also Love’s Coachella, Flying J Thousand Palms, Pilot North Palm Springs, Pilot Mecca, Pilot Rialto, Pilot Perris, Flying J Fontana, and the I-15 High Desert CAT cluster. Riverside County landfills have scales for dump traffic — call first, they are not ticket shops. Corridor pages: <a href="/ontario/">Ontario / I-10 West</a> · <a href="/coachella/">Coachella Valley / I-10</a> · <a href="/i-15/">I-15 / High Desert</a>.</p>
    <p class="meta-line">{n_ie} verified listings · {n_sbd} San Bernardino County · {n_riv} Riverside County · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · {len(call)} call-first landfills · CDFA Riverside + San Bernardino loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div data-filter-section>
  <h2 class="section-h" id="dedicated">Dedicated public scale</h2>
  <p class="section-note">ScaleRegistry lists Superior Scale House in Colton the same way it lists the Lancaster 80' house we already carry. It does not publish hours, fees, or a phone. CDFA Riverside also names Blythe Public Scales, LLC — that dedicated house is featured on the <a href="/coachella/">Coachella Valley / I-10</a> page (and appears in this county filter). We did not invent hours or fees. Call before you drive.</p>
  <div class="cards">{cards_d}</div>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Love’s / Pilot / Flying J</h2>
  <p class="section-note">We list only Inland Empire CAT stops verified on the operator’s own location page. New this compile: TA Ontario #0162 and Petro Ontario #0026 (Guasti Rd / I-10 Milliken — TA/Petro own pages), Flying J #1009 Mira Loma (Pilot FAQ confirms CAT), Pilot #1326 Colton (Pilot FAQ confirms CAT) — corridor write-up on <a href="/ontario/">Ontario / I-10 West</a>. Also Pilot #1328 Rialto, Pilot Dealer #1458 Perris, the I-10 Coachella Valley cluster (Love’s #207, Flying J #765, Pilot #307, Pilot Dealer #1384 — <a href="/coachella/">Coachella Valley / I-10</a>), Flying J Fontana (I-10 Exit 61), and the I-15 High Desert cluster (Love’s #374, Pilot #282, Flying J #614 Barstow + Pilot #381 Hesperia — <a href="/i-15/">I-15 / High Desert</a>). Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="call-first">Call first — Riverside County landfills</h2>
  <p class="section-note">These are dump sites with a scale at the gate. Riverside County Waste Resources publishes operating hours. That is not a promise they will issue a weighmaster certificate to a walk-up U-Haul, RV, or horse trailer. San Bernardino County’s landfill-hours table did not come through as a usable list on this compile, so those sites are omitted rather than guessed.</p>
  <table class="compact">
    <caption>Riverside County landfills — dump traffic, walk-up ticket not verified</caption>
    <thead><tr><th>Place</th><th>Phone</th><th>Type</th><th>Walk-up</th></tr></thead>
    <tbody>{rows}</tbody>
  </table>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>CDFA Riverside (c=33) and San Bernardino (c=36) both loaded this compile. Hours, fees, and livestock policy at Superior Scale House and Blythe Public Scales still unpublished. Whether any Riverside County landfill will sell a civilian weighmaster ticket. CAT staffing (store is listed 24h; scale is not independently sourced). TA Coachella omitted (third-party only). Temecula / Corona Love’s without own-page CAT confirmation omitted. CDFA San Bernardino industrial / quarry / scrap rows not added as featured walk-up cards.</p>
  </div>
  <p class="cite">Sources: <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry</a> · <a href="https://apps1.cdfa.ca.gov/publicscales/view.aspx?c=33">CDFA Riverside public scales</a> · <a href="https://apps1.cdfa.ca.gov/publicscales/view.aspx?c=36">CDFA San Bernardino public scales</a> · <a href="https://www.ta-petro.com/location/ca/ta-ontario/">TA Ontario</a> · <a href="https://www.ta-petro.com/location/ca/petro-ontario/">Petro Ontario</a> · <a href="https://locations.pilotflyingj.com/us/ca/mira-loma/11053-riverside-dr">Flying J #1009 Mira Loma</a> · <a href="https://locations.pilotflyingj.com/us/ca/colton/2300-e-steel-rd">Pilot #1326 Colton</a> · <a href="https://www.loves.com/locations/ca/barstow/loves-travel-stop-barstow-374">Love’s #374 Barstow</a> · <a href="https://locations.pilotflyingj.com/us/ca/fontana/14320-slover-ave">Flying J #1177 Fontana</a> · <a href="https://locations.pilotflyingj.com/us/ca/rialto/2325-sierra-lakes-pkwy">Pilot #1328 Rialto</a> · <a href="https://locations.pilotflyingj.com/us/ca/perris/23261-cajalco-expressway">Pilot Dealer #1458 Perris</a> · <a href="https://www.loves.com/locations/ca/coachella/loves-travel-stop-coachella-207">Love’s #207 Coachella</a> · <a href="https://rcwaste.org/routine-waste">Riverside County Waste Resources</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished)</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/ontario/">Ontario / I-10 West public scales</a></li>
      <li><a href="/coachella/">Coachella Valley / I-10 public scales</a></li>
      <li><a href="/i-15/">I-15 / High Desert public scales</a></li>
      <li><a href="/los-angeles/">Los Angeles County public scales</a></li>
      <li><a href="/orange-county/">Orange County public scales</a></li>
      <li><a href="/san-diego/">San Diego County public scales</a></li>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(ie)


def sd_body():
    sd = [s for s in STATIONS if s["county"] == "san-diego"]
    dedicated = [s for s in sd if s["display_group"] == "dedicated"]
    cat = [s for s in sd if s["display_group"] == "cat"]
    call = [s for s in sd if s["display_group"] == "call_first"]
    enf = [s for s in sd if s["display_group"] == "enforcement"]
    cards_d = "\n".join(card(s) for s in dedicated)
    cards_c = "\n".join(card(s) for s in cat)
    rows = "\n".join(compact_row(s) for s in sorted(call, key=lambda x: (x["city"], x["name"])))
    enf_html = "\n".join(card(s) for s in enf)
    n = len(sd)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">San Diego County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in San Diego County</h1>
    <p class="lede">Three dedicated public houses publish walk-up weighmaster tickets (Allstate Poway and Oceanside, Eckert’s San Marcos). Pilot Otay Mesa lists a CAT Scale on Pilot’s own location page. EDCO La Mesa, Truck Net Otay, and Miramar Landfill are call-first. San Onofre on I-5 is CHP enforcement — not a ticket window. CDFA’s San Diego grid (c=37) did not load on this compile.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated houses · {len(cat)} CAT stop · {len(call)} call-first · {len(enf)} enforcement do-not-go · CDFA county grid not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div data-filter-section>
  <h2 class="section-h" id="dedicated">Dedicated public scales</h2>
  <p class="section-note">Operator pages describe Weighmaster certificates for DMV and military PPM/DITY. Allstate’s shared public-scales page lists a $25 certified-weight fee; Eckert’s public-scale page lists $10 empty+heavy on the same ticket. Livestock policy is still unknown. Call ahead — hours move.</p>
  <div class="cards">{cards_d}</div>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Pilot</h2>
  <p class="section-note">We list only San Diego County CAT stops verified on the operator’s own location page. Pilot #343 Otay Mesa (Piper Ranch Rd) lists CAT Scale as an amenity. Love’s URLs marketed as San Diego / Otay / Alpine / Pala / San Marcos did not resolve to San Diego County stores on this compile, so no Love’s CAT is listed. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="call-first">Call first — transfer, industrial, landfill</h2>
  <p class="section-note">EDCO La Mesa advertises a public scale for Weighmaster Certificates on its own facility page, but it is still a transfer/disposal site. Truck Net Otay publishes a certified scale without walk-up hours. Miramar Landfill scales weigh dump traffic for city fees — not a published ticket shop.</p>
  <table class="compact">
    <caption>San Diego County — call first / walk-up ticket not fully verified</caption>
    <thead><tr><th>Place</th><th>Phone</th><th>Type</th><th>Walk-up</th></tr></thead>
    <tbody>{rows}</tbody>
  </table>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>San Onofre on I-5 (near Oceanside) is a pair of CHP commercial vehicle enforcement facilities on the Caltrans CVEF list. It is not a public scale. You will not buy a certified ticket for a move, an RV, or a horse trailer here.</p>
    {enf_html}
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>CDFA San Diego (c=37) public-scale grid: WAF-blocked on curl this compile; no browser extract. Phones for Allstate Poway/Oceanside (not on the operator scale pages we fetched). Exact street number for Eckert’s Bent St entrance. Love’s / TA / other Pilot CAT stops inside the county on their own amenity lists. Whether Miramar or Otay Landfill will sell a civilian weighmaster ticket. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://amove.com/resource-center/public-scales/">Allstate Logistics public scales</a> · <a href="https://eckertsmoving.com/services/public-scale/">Eckert’s public scale</a> · <a href="https://locations.pilotflyingj.com/us/ca/san-diego/1497-piper-ranch-rd">Pilot #343 Otay Mesa</a> · <a href="https://poway.edcodisposal.com/public-facilities/edco-station-la-mesa/">EDCO La Mesa</a> · <a href="https://www.trucknetllc.com/service/scale-3">Truck Net</a> · <a href="https://www.sandiego.gov/environmental-services/miramar">Miramar Landfill</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans CVEF</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/los-angeles/">Los Angeles County public scales</a></li>
      <li><a href="/orange-county/">Orange County public scales</a></li>
      <li><a href="/inland-empire/">Inland Empire public scales</a></li>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(sd)




def phoenix_body():
    # Explicit metro IDs so I-8 Gila Bend and I-10 Tonopah Maricopa rows stay on corridor pages only.
    order = [
        "flying-j-611-phoenix",
        "pilot-459-avondale",
        "loves-659-tolleson",
        "loves-328-chandler",
        "pilot-1399-litchfield-park",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    phx = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in phx if s["display_group"] == "dedicated"]
    cat = [s for s in phx if s["display_group"] == "cat"]
    call = [s for s in phx if s["display_group"] == "call_first"]
    enf = [s for s in phx if s["display_group"] == "enforcement"]
    cards_d = "\n".join(card(s) for s in dedicated) if dedicated else ""
    cards_c = "\n".join(card(s) for s in cat)
    rows = "\n".join(compact_row(s) for s in sorted(call, key=lambda x: (x["city"], x["name"]))) if call else ""
    enf_html = "\n".join(card(s) for s in enf) if enf else ""
    n = len(phx)
    if dedicated:
        dedicated_block = f"""
  <div data-filter-section>
  <h2 class="section-h" id="dedicated">Dedicated public scales</h2>
  <p class="section-note">Operator pages that publish walk-up weighmaster tickets for civilians.</p>
  <div class="cards two">{cards_d}</div>
  </div>
"""
    else:
        dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house</h2>
    <p>ScaleRegistry’s public-weighing page lists Colton, Lancaster, Merced, and Selma for California — <strong>no Phoenix / Maricopa dedicated house</strong>. Arizona Department of Agriculture publishes weighmaster <em>licensing</em> how-to, not a facility directory like California’s CDFA county grids. We are not inventing a walk-up house from industrial scale vendors or third-party trucker directories.</p>
  </div>
"""
    if call:
        call_block = f"""
  <div data-filter-section>
  <h2 class="section-h" id="call-first">Call first</h2>
  <p class="section-note">Industrial / landfill / transfer rows only when an official page mentions public weighing.</p>
  <table class="compact">
    <caption>Phoenix metro — call first</caption>
    <thead><tr><th>Place</th><th>Phone</th><th>Type</th><th>Walk-up</th></tr></thead>
    <tbody>{rows}</tbody>
  </table>
  </div>
"""
    else:
        call_block = ""
    enf_block = f"""
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>ADOT Enforcement and Compliance runs ports of entry and virtual truck-screening sites. Those are for commercial vehicle enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load.</p>
    <ul>
      <li><strong>Sacaton Rest Area (I-10 between Phoenix and Casa Grande)</strong> — ADOT virtual port / weigh-in-motion screening for commercial vehicles.</li>
      <li><strong>I-10 Ehrenberg and San Simon ports of entry</strong> — state POEs on the California and New Mexico ends of I-10 (far from metro Phoenix; still not ticket shops).</li>
    </ul>
    {enf_html}
    <p class="cite">Sources: <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT — Virtual Port Technology</a> · <a href="https://azdot.gov/mvd/services/enforcement/port-entry-locations">ADOT — Port of Entry Locations</a></p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Phoenix metro · Maricopa County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in Phoenix metro</h1>
    <p class="lede">Arizona has no CDFA-style public county scale grid. ScaleRegistry lists no Phoenix dedicated house. What we can verify tonight: five CAT Scales on Pilot Flying J and Love’s <em>own</em> location pages — I-10 cluster (Avondale, Tolleson, Phoenix Latham, Chandler) plus Pilot Dealer #1399 Litchfield Park on Loop 303 / Camelback. City of Phoenix / Maricopa landfill pages describe disposal weigh stations for facility traffic — not a published walk-up weighmaster ticket shop — so they are omitted rather than guessed.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · {len(call)} call-first · AZ facility grid: none published like CDFA</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Pilot / Flying J and Love’s</h2>
  <p class="section-note">We list only Maricopa County CAT stops verified on the operator’s own location page. Flying J #611 (Phoenix / Latham), Pilot #459 (Avondale), Love’s #659 (Tolleson), Love’s #328 (Chandler), and Pilot Dealer #1399 (Litchfield Park / Camelback) each list CAT Scale / CAT Scales as an amenity. Pilot’s Phoenix city list also shows #1433 and #1194 — those rows do <strong>not</strong> list CAT, so they are not here. Love’s #280 Buckeye amenities on loves.com did not include CAT Scales on this compile. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  {call_block}
  {enf_block}

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Maricopa with an operator page that sells walk-up weighmaster certificates. TA Phoenix (Latham) newsroom mentions a “Scale” but not CAT Scale — omitted until TA’s own location page confirms CAT. Other Pilot / Love’s / TA metro stores on their amenity lists. Whether a City of Phoenix or Maricopa transfer/landfill gate will sell a civilian weighmaster ticket (official pages we checked describe disposal permits and facility weigh-ins, not public ticket shops). Livestock policy everywhere. Arizona printed-ticket quirks vs California Weighmaster Certificate rules for PPM movers crossing state lines. Temecula / Corona Love’s still have no loves.com store pages to verify.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/az/phoenix/6700-w-latham-st">Flying J #611 Phoenix</a> · <a href="https://locations.pilotflyingj.com/us/az/avondale/900-n-99th-ave">Pilot #459 Avondale</a> · <a href="https://www.loves.com/locations/az/tolleson/loves-travel-stop-tolleson-659">Love’s #659 Tolleson</a> · <a href="https://www.loves.com/locations/az/chandler/loves-travel-stop-chandler-328">Love’s #328 Chandler</a> · <a href="https://locations.pilotflyingj.com/us/az/litchfield-park/15112-west-camelback-road">Pilot Dealer #1399 Litchfield Park</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · <a href="https://agriculture.az.gov/weights-measures/licensing/weighmaster">AZ Ag weighmaster licensing</a> · <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT Virtual Port</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/casa-grande-eloy/">Casa Grande / Eloy / I-10 public scales</a></li>
      <li><a href="/gila-bend-yuma/">Gila Bend / Yuma / I-8 public scales</a></li>
      <li><a href="/quartzsite-ehrenberg/">Quartzsite / Ehrenberg / I-10 public scales</a></li>
      <li><a href="/kingman/">Kingman / I-40 public scales</a></li>
      <li><a href="/los-angeles/">Los Angeles County public scales</a></li>
      <li><a href="/san-diego/">San Diego County public scales</a></li>
      <li><a href="/inland-empire/">Inland Empire public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(phx)




def sacramento_body():
    order = [
        "pilot-168-dunnigan",
        "loves-652-williams",
        "flying-j-617-lodi",
        "flying-j-1017-lathrop",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    sac = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in sac if s["display_group"] == "dedicated"]
    cat = [s for s in sac if s["display_group"] == "cat"]
    call = [s for s in sac if s["display_group"] == "call_first"]
    enf = [s for s in sac if s["display_group"] == "enforcement"]
    cards_d = "\n".join(card(s) for s in dedicated) if dedicated else ""
    cards_c = "\n".join(card(s) for s in cat)
    rows = "\n".join(compact_row(s) for s in sorted(call, key=lambda x: (x["city"], x["name"]))) if call else ""
    n = len(sac)
    n_yolo = sum(1 for s in sac if s["county"] == "yolo")
    n_colusa = sum(1 for s in sac if s["county"] == "colusa")
    n_sj = sum(1 for s in sac if s["county"] == "san-joaquin")
    if dedicated:
        dedicated_block = f"""
  <div data-filter-section>
  <h2 class="section-h" id="dedicated">Dedicated public scales</h2>
  <p class="section-note">Operator pages that publish walk-up weighmaster tickets for civilians.</p>
  <div class="cards two">{cards_d}</div>
  </div>
"""
    else:
        dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in this corridor</h2>
    <p>ScaleRegistry’s public-weighing page still lists Colton, Lancaster, Merced, and Selma for California — <strong>no Sacramento / West Sacramento / Stockton dedicated house</strong>. CDFA Sacramento, Yolo, Colusa, and San Joaquin county grids did not load on this compile (WAF blocked). We are not inventing a walk-up house from third-party trucker directories or industrial scale vendors.</p>
  </div>
"""
    if call:
        call_block = f"""
  <div data-filter-section>
  <h2 class="section-h" id="call-first">Call first</h2>
  <p class="section-note">Industrial / landfill / plant rows only when an official page mentions public weighing.</p>
  <table class="compact">
    <caption>Sacramento approaches — call first</caption>
    <thead><tr><th>Place</th><th>Phone</th><th>Type</th><th>Walk-up</th></tr></thead>
    <tbody>{rows}</tbody>
  </table>
  </div>
"""
    else:
        call_block = ""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Sacramento approaches · Yolo · Colusa · San Joaquin · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Sacramento (I-5 approaches)</h1>
    <p class="lede">Four CAT Scales verified on Pilot Flying J and Love’s <em>own</em> location pages on the I-5 corridor that serves Sacramento: Dunnigan and Williams to the north, Lodi and Lathrop to the south. ScaleRegistry lists no Sacramento dedicated house. CDFA county grids for this corridor did not load (WAF blocked). Pilot Dealer #879 on El Centro Rd in Sacramento lists showers and truck parking but <strong>not</strong> CAT Scale on Pilot’s amenity list, so it is omitted.</p>
    <p class="meta-line">{n} verified listings · {n_yolo} Yolo · {n_colusa} Colusa · {n_sj} San Joaquin · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · CDFA grids not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Pilot / Flying J and Love’s</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Pilot #168 (Dunnigan / I-5 Exit 554), Love’s #652 (Williams / I-5 Exit 578), Flying J #617 (Lodi / I-5 Exit 485), and Flying J #1017 (Lathrop / I-5 Exit 465) each list CAT Scale / CAT Scales. Flying J #618 Ripon, Love’s #223 Ripon, ONE9 #1361 Lodi, and Love’s #538 Lodi now live on the <a href="/highway-99/">Hwy 99 / Stockton approaches</a> page. Love’s #441 Santa Nella is on <a href="/grapevine/">Grapevine / I-5</a>. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  {call_block}

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA Sacramento, Yolo, Colusa, and San Joaquin public-scale grids (blocked on this compile). Any dedicated walk-up weighmaster house in metro Sacramento with an operator page. West Sacramento CAT #3390 appears on third-party trucker pages — omitted until CAT’s own locator or a Pilot/Love’s page confirms it for this directory. Other Pilot / Flying J / Love’s / TA CAT stops on I-5 / I-80 whose own pages list CAT. Hwy 99 Ripon / ONE9 Lodi / Love’s Lodi moved to <a href="/highway-99/">Hwy 99 / Stockton</a>. Livestock policy everywhere. Lat/lng for Love’s Williams.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/ca/dunnigan/30035-county-road-8">Pilot #168 Dunnigan</a> · <a href="https://www.loves.com/locations/ca/williams/loves-travel-stop-williams-652">Love’s #652 Williams</a> · <a href="https://locations.pilotflyingj.com/us/ca/lodi/15100-thorton-rd">Flying J #617 Lodi</a> · <a href="https://locations.pilotflyingj.com/us/ca/lathrop/345-roth-rd">Flying J #1017 Lathrop</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · CDFA Sacramento/Yolo/Colusa/San Joaquin grids: blocked</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/highway-99/">Hwy 99 / Stockton approaches public scales</a></li>
      <li><a href="/reno-sparks/">Reno / Sparks / Fernley / I-80 public scales</a></li>
      <li><a href="/grapevine/">Grapevine / I-5 mid-CA public scales</a></li>
      <li><a href="/central-valley/">Central Valley public scales</a></li>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
      <li><a href="/los-angeles/">Los Angeles County public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(sac)




def grapevine_body():
    ids = {
        "flying-j-616-lebec",
        "loves-441-santa-nella",
        "loves-807-patterson",
        "flying-j-1080-patterson",
    }
    gv = [s for s in STATIONS if s["id"] in ids]
    # Keep Grapevine → Santa Nella → Patterson (Love's then Flying J) order
    order = [
        "flying-j-616-lebec",
        "loves-441-santa-nella",
        "loves-807-patterson",
        "flying-j-1080-patterson",
    ]
    by_id = {s["id"]: s for s in gv}
    gv = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in gv if s["display_group"] == "dedicated"]
    cat = [s for s in gv if s["display_group"] == "cat"]
    call = [s for s in gv if s["display_group"] == "call_first"]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(gv)
    n_kern = sum(1 for s in gv if s["county"] == "kern")
    n_merced = sum(1 for s in gv if s["county"] == "merced")
    n_stan = sum(1 for s in gv if s["county"] == "stanislaus")
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Grapevine · I-5 mid-California · Kern · Merced · Stanislaus · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on the Grapevine / I-5 mid-California corridor</h1>
    <p class="lede">Four CAT Scales verified on Pilot Flying J and Love’s <em>own</em> location pages between the Grapevine and the north Central Valley: Flying J #616 Lebec (I-5 Exit 205), Love’s #441 Santa Nella (I-5 Exit 407), and the Patterson Exit 434 pair — Love’s #807 and Flying J #1080. Love’s #441 also appears with TA #0163 and Petro #0346 on the dedicated <a href="/santa-nella/">Santa Nella / I-5</a> cluster page. No ScaleRegistry dedicated walk-up house on this corridor stretch. CDFA Kern / Merced / Stanislaus grids did not load on this compile (WAF blocked). Flying J #618 Ripon and Love’s #223 Ripon (CA-99) ship on the <a href="/highway-99/">Hwy 99 / Stockton</a> page.</p>
    <p class="meta-line">{n} verified listings · {n_kern} Kern · {n_merced} Merced · {n_stan} Stanislaus · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · CDFA grids not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this corridor stretch</h2>
    <p>ScaleRegistry’s California public-weighing list still points to Selma and Merced for the broader Central Valley — not a Grapevine or Patterson walk-up house. Use the <a href="/central-valley/">Central Valley page</a> for those dedicated houses. We are not inventing a civilian ticket shop from third-party trucker directories.</p>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Pilot / Flying J and Love’s (I-5)</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Flying J #616 (Lebec / Grapevine), Love’s #441 (Santa Nella), Love’s #807 (Patterson), and Flying J #1080 (Patterson) each list CAT Scale / CAT Scales. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) — including Grapevine-area enforcement sites — are for commercial enforcement, not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA Kern, Merced, and Stanislaus public-scale grids (blocked on this compile). Lat/lng for Love’s Santa Nella and Love’s Patterson. Other I-5 CAT stops whose own pages list CAT (Madera, Firebaugh-area, etc.). Hwy 99 Ripon / ONE9 Lodi / Love’s Lodi are on <a href="/highway-99/">Hwy 99 / Stockton</a>. West Sacramento CAT #3390 still third-party only. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/ca/lebec/42810-frazier-mountain-park-rd">Flying J #616 Lebec</a> · <a href="https://www.loves.com/locations/ca/santa-nella/loves-travel-stop-santa-nella-441">Love’s #441 Santa Nella</a> · <a href="https://www.loves.com/locations/ca/patterson/loves-travel-stop-patterson-807">Love’s #807 Patterson</a> · <a href="https://locations.pilotflyingj.com/us/ca/patterson/2275-sperry-ave">Flying J #1080 Patterson</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · CDFA Kern/Merced/Stanislaus grids: blocked</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/santa-nella/">Santa Nella / I-5 public scales</a></li>
      <li><a href="/wheeler-ridge/">Wheeler Ridge / I-5 public scales</a></li>
      <li><a href="/highway-99/">Hwy 99 / Stockton approaches public scales</a></li>
      <li><a href="/central-valley/">Central Valley public scales</a></li>
      <li><a href="/sacramento/">Sacramento approaches public scales</a></li>
      <li><a href="/los-angeles/">Los Angeles County public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(gv)





def highway99_body():
    order = [
        "flying-j-618-ripon",
        "loves-223-ripon",
        "one9-1361-lodi",
        "loves-538-lodi",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    h99 = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in h99 if s["display_group"] == "dedicated"]
    cat = [s for s in h99 if s["display_group"] == "cat"]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(h99)
    n_ripon = sum(1 for s in h99 if s["city"] == "Ripon")
    n_lodi = sum(1 for s in h99 if s["city"] == "Lodi")
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Hwy 99 · Stockton approaches · San Joaquin · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on Hwy 99 / Stockton approaches</h1>
    <p class="lede">Four CAT Scales verified on Pilot Flying J and Love’s <em>own</em> location pages for the CA-99 / Stockton approaches: Flying J #618 and Love’s #223 at Ripon (CA-99 Exit 237 / 237B), plus ONE9 #1361 and Love’s #538 at Lodi (I-5 Exit 485 — the north-of-Stockton interchange that feeds Hwy 99 traffic). No ScaleRegistry dedicated walk-up house in Stockton / Manteca / Ripon. CDFA San Joaquin / Stanislaus grids did not load on this compile (WAF blocked). Modesto Truck Plaza / Vanco Stockton appear on third-party CAT directories only — omitted until an operator page confirms CAT for this directory.</p>
    <p class="meta-line">{n} verified listings · {n_ripon} Ripon · {n_lodi} Lodi · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · CDFA grids not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this corridor</h2>
    <p>ScaleRegistry’s California public-weighing list still points to Selma and Merced for the broader Central Valley — <strong>no Stockton / Manteca / Ripon / Modesto dedicated house</strong>. Use the <a href="/central-valley/">Central Valley page</a> for Selma and Merced. We are not inventing a civilian ticket shop from third-party trucker directories.</p>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Pilot / Flying J, Love’s, and ONE9</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Flying J #618 (Ripon / CA-99 Exit 237), Love’s #223 (Ripon / Exit 237B), ONE9 #1361 (Lodi / I-5 Exit 485), and Love’s #538 (Lodi / I-5 Exit 485) each list CAT Scale / CAT Scales. Flying J #617 Lodi and Flying J #1017 Lathrop stay on the <a href="/sacramento/">Sacramento approaches</a> page. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA San Joaquin and Stanislaus public-scale grids (blocked on this compile). Any dedicated walk-up weighmaster house in Stockton / Manteca / Modesto with an operator page. Modesto Truck Plaza (Hwy 99 Exit 223) and Vanco Truck &amp; Auto Plaza (Stockton / I-5 Exit 471) appear on third-party CAT directories — omitted until an operator page or CAT’s own locator confirmation is used as our primary source for this directory. Love’s #736 Madera and Pilot #365 Madera now ship on the <a href="/madera/">Madera / Hwy 99</a> page. ONE9 #1424 Westley has no CAT amenity on Pilot’s page. Lat/lng for Love’s Ripon and Love’s Lodi. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/ca/ripon/1501-n-jack-tone-rd">Flying J #618 Ripon</a> · <a href="https://www.loves.com/locations/ca/ripon/loves-travel-stop-ripon-223">Love’s #223 Ripon</a> · <a href="https://locations.pilotflyingj.com/us/ca/lodi/14749-thornton-rd">ONE9 #1361 Lodi</a> · <a href="https://www.loves.com/locations/ca/lodi/loves-travel-stop-lodi-538">Love’s #538 Lodi</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · CDFA San Joaquin/Stanislaus grids: blocked</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/sacramento/">Sacramento approaches public scales</a></li>
      <li><a href="/grapevine/">Grapevine / I-5 mid-CA public scales</a></li>
      <li><a href="/madera/">Madera / Hwy 99 public scales</a></li>
      <li><a href="/central-valley/">Central Valley public scales</a></li>
      <li><a href="/los-angeles/">Los Angeles County public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(h99)




def madera_body():
    order = [
        "loves-736-madera",
        "pilot-365-madera",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    mad = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in mad if s["display_group"] == "dedicated"]
    cat = [s for s in mad if s["display_group"] == "cat"]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(mad)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Madera · Hwy 99 · Madera County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on Hwy 99 at Madera</h1>
    <p class="lede">Two CAT Scales verified on Pilot Flying J and Love’s <em>own</em> location pages at the north-Madera CA-99 exits: Love’s #736 (Exit 157 / Avenue 17) and Pilot #365 (Exit 159 / Ave 18 1/2). No ScaleRegistry dedicated walk-up house in Madera. CDFA Madera grid did not load on this compile (WAF blocked). Nearby EZ Trip #1275 (Ave 12) does not list CAT on Pilot’s page — omitted. For Selma and Merced dedicated houses, use the <a href="/central-valley/">Central Valley</a> page; for Hwy 99 Ripon / Stockton approaches, see <a href="/highway-99/">Hwy 99 / Stockton</a>.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · CDFA grid not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Madera</h2>
    <p>ScaleRegistry’s California public-weighing list still points to <strong>Selma</strong> and <strong>Merced</strong> for the broader Central Valley — <strong>no Madera dedicated house</strong>. Use the <a href="/central-valley/">Central Valley page</a> for those walk-up ticket shops. We are not inventing a civilian ticket shop from third-party trucker directories.</p>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Love’s and Pilot</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Love’s #736 (Madera / CA-99 Exit 157) and Pilot #365 (Madera / CA-99 Exit 159) each list CAT Scale / CAT Scales. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA Madera / Fresno public-scale grids (blocked on this compile). Any dedicated walk-up weighmaster house in Madera / Chowchilla with an operator page. Lat/lng for Love’s #736. Livestock policy. Other Hwy 99 CAT stops between Madera and Ripon whose own pages list CAT.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/ca/madera/loves-travel-stop-madera-736">Love’s #736 Madera</a> · <a href="https://locations.pilotflyingj.com/us/ca/madera/22717-ave-18-1/2">Pilot #365 Madera</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · CDFA Madera grid: blocked</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/tulare/">Tulare / Hwy 99 public scales</a></li>
      <li><a href="/highway-99/">Hwy 99 / Stockton approaches public scales</a></li>
      <li><a href="/central-valley/">Central Valley public scales</a></li>
      <li><a href="/grapevine/">Grapevine / I-5 mid-CA public scales</a></li>
      <li><a href="/sacramento/">Sacramento approaches public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(mad)





def tulare_body():
    order = [
        "loves-382-tulare",
        "flying-j-1071-tulare",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    tul = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in tul if s["display_group"] == "dedicated"]
    cat = [s for s in tul if s["display_group"] == "cat"]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(tul)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Tulare · Hwy 99 · Tulare County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on Hwy 99 at Tulare</h1>
    <p class="lede">Two CAT Scales verified on Love’s and Pilot Flying J <em>own</em> location pages at CA-99 Exit 85 in Tulare: Love’s #382 (Blackstone) and Flying J #1071 (Paige Ave). No ScaleRegistry dedicated walk-up house in Tulare. CDFA Tulare grid did not load on this compile (WAF blocked). Third-party CAT listings for Earlimart / Goshen / Visalia are omitted until an operator page we treat as primary confirms CAT. For Selma and Merced dedicated houses, use the <a href="/central-valley/">Central Valley</a> page; for Madera CA-99, see <a href="/madera/">Madera / Hwy 99</a>.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · CDFA grid not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Tulare</h2>
    <p>ScaleRegistry’s California public-weighing list still points to <strong>Selma</strong> and <strong>Merced</strong> for the broader Central Valley — <strong>no Tulare dedicated house</strong>. Use the <a href="/central-valley/">Central Valley page</a> for those walk-up ticket shops. We are not inventing a civilian ticket shop from third-party trucker directories.</p>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Love’s and Flying J</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Love’s #382 (Tulare / CA-99 Exit 85 / Blackstone) and Flying J #1071 (Tulare / CA-99 Exit 85 / Paige Ave) each list CAT Scale / CAT Scales. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA Tulare public-scale grid (blocked on this compile). Any dedicated walk-up weighmaster house in Tulare / Visalia with an operator page. Livestock policy. Other Hwy 99 CAT stops between Madera and Bakersfield (Earlimart, Goshen, Visalia) whose own pages list CAT — not third-party directories.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/ca/tulare/loves-travel-stop-tulare-382">Love’s #382 Tulare</a> · <a href="https://locations.pilotflyingj.com/us/ca/tulare/979-e-paige-ave">Flying J #1071 Tulare</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · CDFA Tulare grid: blocked</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/madera/">Madera / Hwy 99 public scales</a></li>
      <li><a href="/central-valley/">Central Valley public scales</a></li>
      <li><a href="/highway-99/">Hwy 99 / Stockton approaches public scales</a></li>
      <li><a href="/grapevine/">Grapevine / I-5 mid-CA public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(tul)


def bakersfield_body():
    order = [
        "loves-830-bakersfield",
        "pilot-613-bakersfield",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    bak = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in bak if s["display_group"] == "dedicated"]
    cat = [s for s in bak if s["display_group"] == "cat"]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(bak)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Bakersfield · Hwy 99 · Kern County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on Hwy 99 at Bakersfield</h1>
    <p class="lede">Two CAT Scales verified on Love's and Pilot Flying J <em>own</em> location pages on southern Hwy 99 in Bakersfield: Love's #830 (Exit 18 / Taft Hwy) and Pilot #613 (Exit 39 / Zachary Ave). No ScaleRegistry dedicated walk-up house in Bakersfield. CDFA Kern grid did not load on this compile (WAF blocked). For Tulare and Madera Hwy 99 CAT stops, use those corridor pages; for Buttonwillow and Lost Hills I-5, use the <a href="/buttonwillow-lost-hills/">Buttonwillow / Lost Hills</a> page; for Selma and Merced dedicated houses, see the <a href="/central-valley/">Central Valley</a> page.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · CDFA grid not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Bakersfield</h2>
    <p>ScaleRegistry's California public-weighing list still points to <strong>Selma</strong> and <strong>Merced</strong> for the broader Central Valley — <strong>no Bakersfield / Kern County dedicated house</strong>. Use the <a href="/central-valley/">Central Valley page</a> for those walk-up ticket shops. We are not inventing a civilian ticket shop from third-party trucker directories.</p>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Love's and Pilot</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator's own location page. Love's #830 (Bakersfield / Hwy 99 Exit 18 / Taft Hwy) lists CAT Scales; Pilot #613 (Bakersfield / Hwy 99 Exit 39 / Zachary Ave) confirms CAT scale in FAQ. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT's locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans' weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA Kern public-scale grid (blocked on this compile). Any dedicated walk-up weighmaster house in Bakersfield / Kern County with an operator page. Lat/lng for Love's #830 and Pilot #613. Livestock policy. Other Hwy 99 CAT stops south of Tulare (Delano, Earlimart, other Kern locations) whose own pages list CAT — not third-party directories.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/ca/bakersfield/loves-travel-stop-bakersfield-830">Love's #830 Bakersfield</a> · <a href="https://locations.pilotflyingj.com/us/ca/bakersfield/17047-zachary-ave">Pilot #613 Bakersfield</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · CDFA Kern grid: blocked</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/tulare/">Tulare / Hwy 99 public scales</a></li>
      <li><a href="/madera/">Madera / Hwy 99 public scales</a></li>
      <li><a href="/buttonwillow-lost-hills/">Buttonwillow / Lost Hills / I-5 public scales</a></li>
      <li><a href="/central-valley/">Central Valley public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(bak)




def fresno_body():
    order = [
        "selma-certified-public-scale",
        "ez-trip-1277-huron",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    fre = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in fre if s["display_group"] == "dedicated"]
    cat = [s for s in fre if s["display_group"] == "cat"]
    cards_d = "\n".join(card(s) for s in dedicated)
    cards_c = "\n".join(card(s) for s in cat)
    n = len(fre)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Fresno · Hwy 99 · I-5 · Fresno County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in Fresno County</h1>
    <p class="lede">One ScaleRegistry dedicated walk-up house plus one CAT Scale verified on Pilot Flying J’s <em>own</em> location page in Fresno County: <strong>Selma Certified Public Scale</strong> (Hwy 99 / Mountain View Ave) and <strong>EZ Trip #1277 Huron</strong> (I-5 Exit 319 / S. Lassen Ave). No Love’s or Pilot city store page in Fresno / Fowler / Kingsburg / Clovis / Firebaugh / Coalinga listed CAT on this compile. CDFA Fresno grid (c=10) WAF-blocked. Selma also appears on the broader <a href="/central-valley/">Central Valley</a> page; Madera and Tulare Hwy 99 CAT stops ship on their corridor pages.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated house · {len(cat)} CAT stop · CDFA grid not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div data-filter-section>
  <h2 class="section-h" id="dedicated">Dedicated public scale</h2>
  <p class="section-note">Selma Certified Public Scale is on ScaleRegistry’s California public-weighing list and on the operator’s own site. Call to confirm they will weigh your civilian U-Haul, RV, horse trailer, or PPM combination and issue a California weighmaster certificate. Livestock policy not published. Not a DOT station.</p>
  <div class="cards">{cards_d}</div>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at EZ Trip (Pilot network)</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. EZ Trip #1277 Huron (I-5 Exit 319) lists CAT Scale among amenities and the FAQ confirms a CAT scale. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops. Third-party CAT pins in Fresno / Fowler / Traver omitted until an operator page we treat as primary confirms CAT.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA Fresno public-scale grid (blocked on this compile). Any second Fresno / Fowler / Kingsburg / Clovis / Firebaugh / Coalinga CAT stop whose <em>own</em> operator page lists CAT. Livestock policy at Selma. Hours / fees beyond Selma’s published store window. TA Livingston #0170 now ships on the <a href="/merced/">Merced / Hwy 99</a> page with Highway 59 Scales.</p>
  </div>
  <p class="cite">Sources: <a href="https://selmacertifiedpublicscale.com/">Selma Certified Public Scale</a> · <a href="https://locations.pilotflyingj.com/us/ca/huron/44779-s.-lassen-avenue">EZ Trip #1277 Huron</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · CDFA Fresno grid: blocked</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/central-valley/">Central Valley public scales</a></li>
      <li><a href="/merced/">Merced / Hwy 99 public scales</a></li>
      <li><a href="/madera/">Madera / Hwy 99 public scales</a></li>
      <li><a href="/tulare/">Tulare / Hwy 99 public scales</a></li>
      <li><a href="/bakersfield/">Bakersfield / Hwy 99 public scales</a></li>
      <li><a href="/buttonwillow-lost-hills/">Buttonwillow / Lost Hills / I-5 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(fre)





def merced_body():
    order = [
        "highway-59-scales-merced",
        "ta-livingston-0170",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    mer = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in mer if s["display_group"] == "dedicated"]
    cat = [s for s in mer if s["display_group"] == "cat"]
    cards_d = "\n".join(card(s) for s in dedicated)
    cards_c = "\n".join(card(s) for s in cat)
    n = len(mer)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Merced · Livingston · Hwy 99 · Merced County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on Hwy 99 at Merced and Livingston</h1>
    <p class="lede">One ScaleRegistry dedicated walk-up house plus one CAT Scale verified on TravelCenters of America’s <em>own</em> location page in Merced County: <strong>Highway 59 Scales</strong> (1260 CA-59, Merced) and <strong>TA Livingston #0170</strong> (SR 99 Exit 203 / Winton Parkway). No Love’s or Pilot city store page in Merced / Livingston / Atwater / Los Banos listed CAT on this compile. CDFA Merced grid WAF-blocked. Highway 59 also appears on the broader <a href="/central-valley/">Central Valley</a> page; Santa Nella I-5 CAT stops ship on <a href="/santa-nella/">Santa Nella / I-5</a>.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated house · {len(cat)} CAT stop · CDFA grid not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div data-filter-section>
  <h2 class="section-h" id="dedicated">Dedicated public scale</h2>
  <p class="section-note">Highway 59 Scales is on ScaleRegistry’s California public-weighing list (address and phone). No operator site published hours, fees, or livestock policy on this compile. Call to confirm they will weigh your civilian U-Haul, RV, horse trailer, or PPM combination and issue a California weighmaster certificate. Not a DOT station.</p>
  <div class="cards">{cards_d}</div>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at TA</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. TA #0170 Livingston (SR 99 Exit 203 / Winton Parkway) lists CAT Scale among amenities. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops. ONE9 #1424 Westley (I-5) still deferred — CAT appears in Pilot page JSON/description strings but the visible amenities card was not clear enough for this directory on this compile.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA Merced public-scale grid (blocked on this compile). Hours / fees / livestock at Highway 59 Scales. Any second Merced / Atwater / Los Banos / Gustine CAT stop whose <em>own</em> operator page lists CAT. ONE9 #1424 Westley visible amenities re-check for a Santa Nella / I-5 extension. Redding / Anderson still only has one own-page CAT (TA #0057).</p>
  </div>
  <p class="cite">Sources: <a href="https://scaleregistry.com/companies/highway-59-scales">Highway 59 Scales (ScaleRegistry)</a> · <a href="https://www.ta-petro.com/location/ca/ta-livingston/">TA #0170 Livingston</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · CDFA Merced grid: blocked</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/central-valley/">Central Valley public scales</a></li>
      <li><a href="/fresno/">Fresno / Hwy 99 · I-5 public scales</a></li>
      <li><a href="/madera/">Madera / Hwy 99 public scales</a></li>
      <li><a href="/santa-nella/">Santa Nella / I-5 public scales</a></li>
      <li><a href="/highway-99/">Hwy 99 / Stockton approaches public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(mer)




def salinas_body():
    order = [
        "loves-898-salinas",
        "pilot-237-salinas",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    sal = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in sal if s["display_group"] == "dedicated"]
    cat = [s for s in sal if s["display_group"] == "cat"]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(sal)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Salinas · US-101 · Monterey County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on US-101 at Salinas</h1>
    <p class="lede">Two CAT Scales verified on Love’s and Pilot Flying J <em>own</em> location pages at US-101 Exit 326 in Salinas: Love’s #898 (De La Torre / Exit 326A) and Pilot #237 (Work St / Exit 326B). No ScaleRegistry dedicated walk-up house in Monterey County on this compile. CDFA Monterey grid did not load (WAF blocked). Gilroy Garlic Farm third-party CAT and undeclared Pilot/Love’s Gilroy CAT rows omitted until an operator page we treat as primary confirms CAT. For I-5 inland CAT (Santa Nella / Patterson), use the <a href="/grapevine/">Grapevine / I-5 mid-CA</a> page.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · CDFA grid not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Salinas</h2>
    <p>ScaleRegistry’s California public-weighing list still points to inland Central Valley houses (Selma / Merced) — <strong>no Monterey / Salinas dedicated house</strong> verified on this compile. We are not inventing a civilian ticket shop from third-party trucker directories.</p>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Love’s and Pilot</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Love’s #898 (Salinas / US-101 Exit 326A / De La Torre) and Pilot #237 (Salinas / US-101 Exit 326B / Work St) each list CAT Scale / CAT Scales. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA Monterey public-scale grid (blocked on this compile). Any dedicated walk-up weighmaster house in Salinas / Monterey with an operator page. Livestock policy. Other US-101 CAT stops (Gilroy Garlic Farm, King City, Prunedale) whose own pages list CAT — not third-party directories. Far-north I-5 CAT now ships on the <a href="/weed-yreka/">Weed / Yreka / I-5</a> page.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/ca/salinas/loves-travel-stop-salinas-898">Love’s #898 Salinas</a> · <a href="https://locations.pilotflyingj.com/us/ca/salinas/951-work-st">Pilot #237 Salinas</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · CDFA Monterey grid: blocked</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/grapevine/">Grapevine / I-5 mid-CA public scales</a></li>
      <li><a href="/sacramento/">Sacramento approaches public scales</a></li>
      <li><a href="/highway-99/">Hwy 99 / Stockton approaches public scales</a></li>
      <li><a href="/tulare/">Tulare / Hwy 99 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
"""



def weed_yreka_body():
    order = [
        "pilot-137-weed",
        "ez-trip-1343-yreka",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    wy = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in wy if s["display_group"] == "dedicated"]
    cat = [s for s in wy if s["display_group"] == "cat"]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(wy)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Weed · Yreka · I-5 far north · Siskiyou County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-5 at Weed and Yreka</h1>
    <p class="lede">Two CAT Scales verified on Pilot Flying J <em>own</em> location pages on far-north I-5 in Siskiyou County: Pilot #137 Weed (I-5 Exit 745 / E Vista Dr) and EZ Trip Dealer #1343 Yreka (I-5 Exit 776 / Montague Rd). No ScaleRegistry dedicated walk-up house in Weed / Yreka / Siskiyou on this compile. CDFA Siskiyou grid did not load (WAF blocked). For mid-California I-5 CAT (Lebec / Santa Nella / Patterson), use the <a href="/grapevine/">Grapevine / I-5 mid-CA</a> page; for Sacramento-approach I-5 CAT, use <a href="/sacramento/">Sacramento approaches</a>.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · CDFA grid not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Weed / Yreka</h2>
    <p>ScaleRegistry’s California public-weighing list still points to inland Central Valley houses (Selma / Merced) — <strong>no Siskiyou / Weed / Yreka dedicated house</strong> verified on this compile. We are not inventing a civilian ticket shop from third-party trucker directories.</p>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Pilot and EZ Trip</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Pilot #137 (Weed / I-5 Exit 745 / E Vista Dr) and EZ Trip Dealer #1343 (Yreka / I-5 Exit 776 / Montague Rd) each list CAT Scale. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA Siskiyou public-scale grid (blocked on this compile). Any dedicated walk-up weighmaster house in Weed / Yreka / Mount Shasta with an operator page. Livestock policy. Other far-north I-5 CAT stops whose own pages list CAT — not third-party directories. Mid-north Corning / Orland CAT now ships on the <a href="/corning-orland/">Corning / Orland / I-5</a> page.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/ca/weed/395-e-vista-dr">Pilot #137 Weed</a> · <a href="https://locations.pilotflyingj.com/us/ca/yreka/787-montague-rd">EZ Trip #1343 Yreka</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · CDFA Siskiyou grid: blocked</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/corning-orland/">Corning / Orland / I-5 public scales</a></li>
       <li><a href="/medford-central-point/">Medford / Central Point / Phoenix / I-5 public scales</a></li>
      <li><a href="/grapevine/">Grapevine / I-5 mid-CA public scales</a></li>
      <li><a href="/sacramento/">Sacramento approaches public scales</a></li>
      <li><a href="/central-valley/">Central Valley public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
"""


def corning_orland_body():
    order = [
        "loves-410-corning",
        "petro-corning-0309",
        "pilot-1019-orland",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    co = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in co if s["display_group"] == "dedicated"]
    cat = [s for s in co if s["display_group"] == "cat"]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(co)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Corning · Orland · I-5 mid-north · Tehama · Glenn · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-5 at Corning and Orland</h1>
    <p class="lede">Three CAT Scales verified on Love’s, Petro, and Pilot Flying J <em>own</em> location pages on mid-north I-5 between Sacramento approaches and far-north Weed / Yreka: Love’s #410 Corning and Petro #0309 Corning (both I-5 Exit 630 / South Ave), plus Pilot #1019 Orland (I-5 Exit 619 / Commerce Ln). No ScaleRegistry dedicated walk-up house in Corning / Orland / Tehama / Glenn on this compile. CDFA Tehama and Glenn grids did not load (WAF blocked). For Sacramento-approach I-5 CAT (Williams / Dunnigan), use <a href="/sacramento/">Sacramento approaches</a>; for far-north I-5, use <a href="/weed-yreka/">Weed / Yreka / I-5</a>.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · CDFA grids not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Corning / Orland</h2>
    <p>ScaleRegistry’s California public-weighing list still points to inland Central Valley houses (Selma / Merced / Lancaster) — <strong>no Tehama / Glenn / Corning / Orland dedicated house</strong> verified on this compile. We are not inventing a civilian ticket shop from third-party trucker directories.</p>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Love’s, Petro, and Pilot</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Love’s #410 and Petro #0309 (Corning / I-5 Exit 630 / South Ave) both list CAT Scale; Pilot #1019 (Orland / I-5 Exit 619 / Commerce Ln) lists CAT Scale (FAQ: yes). 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. Cottonwood and other I-5 CVEFs near Redding are not ticket shops. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA Tehama and Glenn public-scale grids (blocked on this compile). Any dedicated walk-up weighmaster house in Corning / Orland / Red Bluff / Willows with an operator page. Livestock policy. Redding / Anderson still only has one own-page CAT (TA Redding #0057) — deferred until a second stop verifies. Other mid-north I-5 CAT stops (Willows / Red Bluff) whose own pages list CAT — not third-party directories.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/ca/corning/loves-travel-stop-corning-410">Love’s #410 Corning</a> · <a href="https://www.ta-petro.com/location/ca/petro-corning/">Petro #0309 Corning</a> · <a href="https://locations.pilotflyingj.com/us/ca/orland/4444-commerce-ln">Pilot #1019 Orland</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · CDFA Tehama / Glenn grids: blocked · TA Redding #0057 still alone for Redding / Anderson</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/weed-yreka/">Weed / Yreka / I-5 public scales</a></li>
      <li><a href="/sacramento/">Sacramento approaches public scales</a></li>
      <li><a href="/grapevine/">Grapevine / I-5 mid-CA public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
"""



def buttonwillow_lost_hills_body():
    order = [
        "ta-buttonwillow-0160",
        "loves-230-lost-hills",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    blh = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in blh if s["display_group"] == "dedicated"]
    cat = [s for s in blh if s["display_group"] == "cat"]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(blh)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Buttonwillow · Lost Hills · I-5 mid-CA · Kern County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-5 at Buttonwillow and Lost Hills</h1>
    <p class="lede">Two CAT Scales verified on TravelCenters of America and Love’s <em>own</em> location pages on mid-I-5 between the Grapevine and Santa Nella: TA #0160 Buttonwillow (I-5 Exit 257 / Highway 58 / Lagoon Drive) and Love’s #230 Lost Hills (I-5 Exit 278 / Highway 46). No ScaleRegistry dedicated walk-up house on this stretch. CDFA Kern grid did not load (WAF blocked). Mid-north Redding / Anderson only had one own-page CAT (TA Redding #0057) on this compile — deferred until a second stop verifies. For Grapevine / Lebec, use <a href="/grapevine/">Grapevine / I-5 mid-CA</a>; for broader Kern CAT (Bakersfield / Tehachapi), use <a href="/central-valley/">Central Valley</a>.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · CDFA grid not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this I-5 stretch</h2>
    <p>ScaleRegistry’s California public-weighing list still points to inland Central Valley houses (Selma / Merced / Lancaster) — <strong>no Buttonwillow / Lost Hills dedicated house</strong> verified on this compile. We are not inventing a civilian ticket shop from third-party trucker directories.</p>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at TA and Love’s</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. TA #0160 (Buttonwillow / I-5 Exit 257 / Lagoon Drive) lists CAT Scale; Love’s #230 (Lost Hills / I-5 Exit 278 / Highway 46) lists CAT Scales. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA Kern public-scale grid (blocked on this compile). Any dedicated walk-up weighmaster house in Buttonwillow / Lost Hills / Wasco with an operator page. Livestock policy. Other mid-I-5 CAT stops (Wheeler Ridge TA/Petro cluster already adjacent to Grapevine coverage) whose own pages list CAT — not third-party directories. Redding / Anderson second CAT stop for a mid-north I-5 own page.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.ta-petro.com/location/ca/ta-buttonwillow/">TA #0160 Buttonwillow</a> · <a href="https://www.loves.com/locations/ca/lost-hills/loves-travel-stop-lost-hills-230">Love’s #230 Lost Hills</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · CDFA Kern grid: blocked · TA Redding #0057 verified but alone (no second mid-north own-page CAT tonight)</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/grapevine/">Grapevine / I-5 mid-CA public scales</a></li>
      <li><a href="/wheeler-ridge/">Wheeler Ridge / I-5 public scales</a></li>
      <li><a href="/central-valley/">Central Valley public scales</a></li>
      <li><a href="/corning-orland/">Corning / Orland / I-5 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
"""



def wheeler_ridge_body():
    order = [
        "ta-wheeler-ridge-0239",
        "petro-wheeler-ridge-0327",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    wr = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in wr if s["display_group"] == "dedicated"]
    cat = [s for s in wr if s["display_group"] == "cat"]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(wr)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Wheeler Ridge · Laval Road · I-5 · Kern County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-5 at Wheeler Ridge</h1>
    <p class="lede">Two CAT Scales verified on TravelCenters of America and Petro <em>own</em> location pages at the I-5 Laval Road / Lake Isabella cluster just north of the Grapevine climb: TA #0239 Wheeler Ridge (5552 South Wheeler Ridge Road, Arvin) and Petro #0327 Wheeler Ridge (5821 Dennis McCarthy Dr., Lebec). Distinct from Flying J #616 Lebec at Frazier Mountain Park Rd on the <a href="/grapevine/">Grapevine / I-5 mid-CA</a> page. No ScaleRegistry dedicated walk-up house here. CDFA Kern grid did not load (WAF blocked). Mid-north Redding / Anderson still only has one own-page CAT (TA Redding #0057) — deferred. For Buttonwillow / Lost Hills farther north on I-5, use <a href="/buttonwillow-lost-hills/">Buttonwillow / Lost Hills / I-5</a>.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · CDFA grid not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house at Wheeler Ridge</h2>
    <p>ScaleRegistry’s California public-weighing list still points to inland Central Valley houses (Selma / Merced / Lancaster) — <strong>no Wheeler Ridge / Arvin / Laval Road dedicated house</strong> verified on this compile. We are not inventing a civilian ticket shop from third-party trucker directories.</p>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at TA and Petro</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. TA #0239 (Wheeler Ridge / I-5 at Lake Isabella or Laval Road) lists CAT Scale; Petro #0327 (Wheeler Ridge / I-5 at Laval Road West) lists CAT Scale. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA Kern public-scale grid (blocked on this compile). Any dedicated walk-up weighmaster house in Wheeler Ridge / Arvin / Lebec with an operator page. Livestock policy. Redding / Anderson second own-page CAT for a mid-north I-5 page. Santa Nella TA/Petro/Love’s cluster now ships on <a href="/santa-nella/">Santa Nella / I-5</a>.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.ta-petro.com/location/ca/ta-wheeler-ridge/">TA #0239 Wheeler Ridge</a> · <a href="https://www.ta-petro.com/location/ca/petro-wheeler-ridge/">Petro #0327 Wheeler Ridge</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · CDFA Kern grid: blocked · TA Redding #0057 still alone for Redding / Anderson</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/grapevine/">Grapevine / I-5 mid-CA public scales</a></li>
      <li><a href="/buttonwillow-lost-hills/">Buttonwillow / Lost Hills / I-5 public scales</a></li>
      <li><a href="/central-valley/">Central Valley public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
"""



def santa_nella_body():
    order = [
        "ta-santa-nella-0163",
        "petro-santa-nella-0346",
        "loves-441-santa-nella",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    sn = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in sn if s["display_group"] == "dedicated"]
    cat = [s for s in sn if s["display_group"] == "cat"]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(sn)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Santa Nella · I-5 · Hwy 33 · Merced County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-5 at Santa Nella</h1>
    <p class="lede">Three CAT Scales verified on TravelCenters of America, Petro, and Love’s <em>own</em> location pages at the Santa Nella I-5 / Hwy 33 cluster: TA #0163 Santa Nella (12310 State Highway 33), Petro #0346 Santa Nella (28991 West Gonzaga), and Love’s #441 Santa Nella (29025 West Plaza Dr / I-5 Exit 407). Love’s #441 also appears on the longer <a href="/grapevine/">Grapevine / I-5 mid-CA</a> corridor page. No ScaleRegistry dedicated walk-up house at Santa Nella itself (Merced Highway 59 Scales is inland on <a href="/merced/">Merced / Hwy 99</a>). CDFA Merced grid did not load (WAF blocked). Mid-north Redding / Anderson still only has one own-page CAT (TA Redding #0057) — deferred.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · CDFA grid not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house at Santa Nella</h2>
    <p>ScaleRegistry’s California public-weighing list still points to inland Central Valley houses (Selma / Merced / Lancaster) — <strong>no Santa Nella dedicated house</strong> verified on this compile. Highway 59 Scales in Merced ships on the <a href="/merced/">Merced / Hwy 99</a> page (and on <a href="/central-valley/">Central Valley</a>). We are not inventing a civilian ticket shop from third-party trucker directories.</p>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at TA, Petro, and Love’s</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. TA #0163 (I-5 &amp; Hwy 33 / State Highway 33) lists CAT Scale; Petro #0346 (Hwy 152 &amp; Hwy 33 / West Gonzaga) lists CAT Scale; Love’s #441 (I-5 Exit 407 / West Plaza Dr.) lists CAT Scales. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA Merced public-scale grid (blocked on this compile). Lat/lng for these three Santa Nella stops. Livestock policy. Redding / Anderson second own-page CAT for a mid-north I-5 page. Petro Corning #0309 (CAT on own page; Exit 630 cluster with Love’s #410) still optional add to Corning / Orland later.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.ta-petro.com/location/ca/ta-santa-nella/">TA #0163 Santa Nella</a> · <a href="https://www.ta-petro.com/location/ca/petro-santa-nella/">Petro #0346 Santa Nella</a> · <a href="https://www.loves.com/locations/ca/santa-nella/loves-travel-stop-santa-nella-441">Love’s #441 Santa Nella</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · CDFA Merced grid: blocked · TA Redding #0057 still alone for Redding / Anderson</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/grapevine/">Grapevine / I-5 mid-CA public scales</a></li>
      <li><a href="/merced/">Merced / Hwy 99 public scales</a></li>
      <li><a href="/central-valley/">Central Valley public scales</a></li>
      <li><a href="/buttonwillow-lost-hills/">Buttonwillow / Lost Hills / I-5 public scales</a></li>
      <li><a href="/wheeler-ridge/">Wheeler Ridge / I-5 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
"""




def i15_body():
    order = [
        "pilot-381-hesperia",
        "loves-barstow-374",
        "flying-j-614-barstow",
        "pilot-282-barstow",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    i15 = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in i15 if s["display_group"] == "dedicated"]
    cat = [s for s in i15 if s["display_group"] == "cat"]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(i15)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">I-15 · High Desert · San Bernardino County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-15 through the High Desert</h1>
    <p class="lede">Four CAT Scales verified on Pilot Flying J and Love’s <em>own</em> location pages on the I-15 High Desert run: Pilot #381 Hesperia (I-15/US-395 Exit 141) and the Barstow Exit 178 cluster — Love’s #374, Flying J #614, and Pilot #282. No ScaleRegistry dedicated walk-up house on this corridor stretch. CDFA San Bernardino grid did not load on this compile (WAF blocked). Pilot Dealer #1272 Yermo does not list CAT on Pilot’s page — omitted. Flying J Fontana (I-10) ships on the <a href="/inland-empire/">Inland Empire</a> page, not here.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · CDFA grid not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this I-15 stretch</h2>
    <p>ScaleRegistry’s California public-weighing list still points to <strong>Superior Scale House in Colton</strong> for the broader Inland Empire — that is south of this High Desert corridor. Use the <a href="/inland-empire/">Inland Empire page</a> for Colton and Coachella. We are not inventing a civilian ticket shop from third-party trucker directories.</p>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Pilot, Flying J, and Love’s</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Pilot #381 (Hesperia / Exit 141), Love’s #374, Flying J #614, and Pilot #282 (Barstow / Exit 178) each list CAT Scale / CAT Scales. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA San Bernardino public-scale grid (blocked on this compile). Any dedicated walk-up weighmaster house in Victorville / Hesperia / Barstow with an operator page. Lat/lng for Love’s #374. Livestock policy. Other I-15 CAT stops south of Hesperia (Temecula / Corona / Eastvale) whose own pages list CAT — not third-party directories. TA Barstow omitted until an operator page we treat as primary confirms CAT for this directory.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/ca/hesperia/8701-us-395">Pilot #381 Hesperia</a> · <a href="https://www.loves.com/locations/ca/barstow/loves-travel-stop-barstow-374">Love’s #374 Barstow</a> · <a href="https://locations.pilotflyingj.com/us/ca/barstow/2611-fisher-blvd">Flying J #614 Barstow</a> · <a href="https://locations.pilotflyingj.com/us/ca/barstow/2591-commerce-pkwy">Pilot #282 Barstow</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · CDFA San Bernardino grid: blocked</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/las-vegas/">Las Vegas / I-15 public scales</a></li>
      <li><a href="/st-george-cedar-city/">St. George / Cedar City / I-15 public scales</a></li>
      <li><a href="/fillmore-nephi/">Fillmore / Nephi / I-15 public scales</a></li>
      <li><a href="/springville-salt-lake/">Springville / Salt Lake / I-15 public scales</a></li>
      <li><a href="/brigham-ogden/">Brigham / Ogden / I-15 public scales</a></li>
      <li><a href="/mccammon-idaho-falls/">McCammon / Idaho Falls / I-15 public scales</a></li>
      <li><a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84 public scales</a></li>
      <li><a href="/twin-falls-burley/">Twin Falls / Burley / I-84 public scales</a></li>
      <li><a href="/reno-sparks/">Reno / Sparks / Fernley / I-80 public scales</a></li>
      <li><a href="/inland-empire/">Inland Empire public scales</a></li>
      <li><a href="/coachella/">Coachella Valley / I-10 public scales</a></li>
      <li><a href="/san-diego/">San Diego County public scales</a></li>
      <li><a href="/los-angeles/">Los Angeles County public scales</a></li>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(i15)


def coachella_body():
    order_dedicated = ["blythe-public-scales"]
    order_cat = [
        "loves-coachella-207",
        "flying-j-765-thousand-palms",
        "pilot-307-north-palm-springs",
        "pilot-1384-mecca",
    ]
    order_call = ["riv-blythe-landfill"]
    by_id = {s["id"]: s for s in STATIONS}
    dedicated = [by_id[i] for i in order_dedicated if i in by_id]
    cat = [by_id[i] for i in order_cat if i in by_id]
    call = [by_id[i] for i in order_call if i in by_id]
    coa = dedicated + cat + call
    cards_d = "\n".join(card(s) for s in dedicated)
    cards_c = "\n".join(card(s) for s in cat)
    rows = "\n".join(compact_row(s) for s in call)
    n = len(coa)
    call_block = ""
    if call:
        call_block = f"""
  <div data-filter-section>
  <h2 class="section-h" id="call-first">Call first — Blythe landfill</h2>
  <p class="section-note">County landfill gate scale for dump traffic. Riverside County Waste Resources publishes dump-site hours — that is not a promise of a walk-up weighmaster ticket for a U-Haul, RV, or horse trailer. Call first.</p>
  <table class="compact">
    <caption>Blythe area — dump traffic, walk-up ticket not verified</caption>
    <thead><tr><th>Place</th><th>Phone</th><th>Type</th><th>Walk-up</th></tr></thead>
    <tbody>{rows}</tbody>
  </table>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Coachella Valley · I-10 East · Riverside County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-10 through the Coachella Valley</h1>
    <p class="lede">CDFA’s Riverside grid (c=33) loaded this compile. <strong>Blythe Public Scales, LLC</strong> is the dedicated walk-up house on that list. Four CAT Scales verified on Love’s and Pilot Flying J <em>own</em> location pages along the I-10 Coachella Valley corridor: Love’s #207 Coachella, Flying J #765 Thousand Palms, Pilot #307 North Palm Springs, and Pilot Dealer #1384 Mecca. TA Coachella omitted (third-party CAT directories only). Ventura deferred (CDFA industrial call-first only — thin for walk-up users). Pilot #1328 Rialto and Pilot Dealer #1458 Perris live on the <a href="/inland-empire/">Inland Empire</a> page, not this corridor filter.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated house · {len(cat)} CAT stops · {len(call)} call-first · CDFA Riverside loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div data-filter-section>
  <h2 class="section-h" id="dedicated">Dedicated public scale</h2>
  <p class="section-note">CDFA Riverside names Blythe Public Scales, LLC. No operator website was used on this compile; hours and fees are not published on the CDFA table. Call before you drive. Not a DOT station.</p>
  <div class="cards">{cards_d}</div>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Love’s / Pilot / Flying J</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Love’s #207 (Coachella / I-10 Exit 146), Flying J #765 (Thousand Palms / Varner Rd), Pilot #307 (North Palm Springs / Indian Canyon), and Pilot Dealer #1384 (Mecca / 66th Ave) each list CAT Scale / CAT Scales. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  {call_block}
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Hours, fees, and livestock policy at Blythe Public Scales (not on CDFA). Operator website for Blythe if one appears. TA Coachella omitted until an operator page we treat as primary confirms CAT. Temecula / Corona Love’s or Pilot stops without own-page CAT confirmation omitted. Ventura CDFA rows are industrial call-first only — deferred as thin for walk-up users. CAT staffing (store listed 24h ≠ published scale schedule).</p>
  </div>
  <p class="cite">Sources: <a href="https://apps1.cdfa.ca.gov/publicscales/view.aspx?c=33">CDFA Riverside public scales</a> · <a href="https://www.loves.com/locations/ca/coachella/loves-travel-stop-coachella-207">Love’s #207 Coachella</a> · <a href="https://locations.pilotflyingj.com/us/ca/thousand-palms/72235-varner-rd">Flying J #765 Thousand Palms</a> · <a href="https://locations.pilotflyingj.com/us/ca/north-palm-springs/6605-n-indian-canyon-dr">Pilot #307 North Palm Springs</a> · <a href="https://locations.pilotflyingj.com/us/ca/mecca/90480-66th-ave">Pilot Dealer #1384 Mecca</a> · <a href="https://rcwaste.org/routine-waste">Riverside County Waste Resources</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished)</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/ontario/">Ontario / I-10 West public scales</a></li>
      <li><a href="/quartzsite-ehrenberg/">Quartzsite / Ehrenberg / I-10 public scales</a></li>
      <li><a href="/inland-empire/">Inland Empire public scales</a></li>
      <li><a href="/i-15/">I-15 / High Desert public scales</a></li>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
      <li><a href="/dump-trailer/">Dump trailer / landfill scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(coa)



def ontario_body():
    order_dedicated = ["superior-scale-house-colton"]
    order_cat = [
        "ta-ontario-0162",
        "petro-ontario-0026",
        "flying-j-1009-mira-loma",
        "pilot-1326-colton",
        "flying-j-1177-fontana",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    dedicated = [by_id[i] for i in order_dedicated if i in by_id]
    cat = [by_id[i] for i in order_cat if i in by_id]
    ont = dedicated + cat
    cards_d = "\n".join(card(s) for s in dedicated)
    cards_c = "\n".join(card(s) for s in cat)
    n = len(ont)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Ontario · I-10 West · Inland Empire · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-10 through Ontario / Mira Loma / Colton</h1>
    <p class="lede">CDFA’s San Bernardino grid (c=36) loaded this compile and names TA Ontario and Petro Ontario on Guasti Rd. Four CAT Scales verified on TA/Petro and Pilot Flying J <em>own</em> location pages: TA #0162 Ontario, Petro #0026 Ontario, Flying J #1009 Mira Loma (CA-60), and Pilot #1326 Colton. Flying J #1177 Fontana (I-10 Exit 61) is the next verified CAT east on the same freeway. <strong>Superior Scale House</strong> in Colton remains the ScaleRegistry dedicated house for this stretch. Coachella Valley / I-10 East is a separate corridor page. Temecula / Corona Love’s omitted (no own-page CAT confirmation used tonight).</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated house · {len(cat)} CAT stops · CDFA San Bernardino loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div data-filter-section>
  <h2 class="section-h" id="dedicated">Dedicated public scale</h2>
  <p class="section-note">ScaleRegistry lists Superior Scale House in Colton. It does not publish hours, fees, or a phone. We did not invent them. Call before you drive. Not a DOT station.</p>
  <div class="cards">{cards_d}</div>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at TA / Petro / Pilot / Flying J</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. TA Ontario and Petro Ontario (I-10 / Milliken / Guasti) each list CAT Scale on ta-petro.com. Flying J #1009 Mira Loma and Pilot #1326 Colton FAQ pages confirm CAT Scale. Flying J Fontana is already on the broader Inland Empire list and sits on this same I-10 run. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Hours, fees, and livestock at Superior Scale House. CAT staffing (store listed 24h ≠ published scale schedule). Temecula / Corona Love’s or TA Murrieta without an operator page we treat as primary for CAT. CDFA San Bernardino industrial / quarry / scrap / truck-stop rows not featured as walk-up ticket shops. TA Coachella still omitted (third-party only).</p>
  </div>
  <p class="cite">Sources: <a href="https://apps1.cdfa.ca.gov/publicscales/view.aspx?c=36">CDFA San Bernardino public scales</a> · <a href="https://www.ta-petro.com/location/ca/ta-ontario/">TA Ontario</a> · <a href="https://www.ta-petro.com/location/ca/petro-ontario/">Petro Ontario</a> · <a href="https://locations.pilotflyingj.com/us/ca/mira-loma/11053-riverside-dr">Flying J #1009 Mira Loma</a> · <a href="https://locations.pilotflyingj.com/us/ca/colton/2300-e-steel-rd">Pilot #1326 Colton</a> · <a href="https://locations.pilotflyingj.com/us/ca/fontana/14320-slover-ave">Flying J #1177 Fontana</a> · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished)</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/inland-empire/">Inland Empire public scales</a></li>
      <li><a href="/coachella/">Coachella Valley / I-10 public scales</a></li>
      <li><a href="/i-15/">I-15 / High Desert public scales</a></li>
      <li><a href="/los-angeles/">Los Angeles County public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(ont)



def imperial_body():
    order = [
        "loves-westmorland-749",
        "pilot-1132-brawley",
        "one9-1447-el-centro",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    imp = [by_id[i] for i in order if i in by_id]
    dedicated = [s for s in imp if s["display_group"] == "dedicated"]
    cat = [s for s in imp if s["display_group"] == "cat"]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(imp)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this corridor</h2>
    <p>ScaleRegistry’s public-weighing page does not list a dedicated Imperial Valley house we used tonight. <strong>Blythe Public Scales</strong> (CDFA Riverside) is the nearest featured dedicated walk-up house and lives on the <a href="/coachella/">Coachella Valley / I-10</a> page. CDFA Imperial (c=13) was WAF-blocked on this compile — we are not inventing a walk-up house from third-party directories.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Imperial Valley · Hwy 86 · I-8 · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in the Imperial Valley (Hwy 86 / I-8)</h1>
    <p class="lede">Three CAT Scales verified on Love’s and Pilot Flying J <em>own</em> location pages: Love’s #749 Westmorland (Hwy 86), Pilot #1132 Brawley (Hwy 111 / Hwy 78), and ONE9 Dealer #1447 El Centro (I-8 Exit 115 / Wake Ave). CDFA Imperial (c=13) was WAF-blocked on this compile. No ScaleRegistry dedicated Imperial house used. Blythe Public Scales (dedicated) is on the <a href="/coachella/">Coachella Valley / I-10</a> page.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · CDFA Imperial blocked</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Love’s / Pilot / ONE9</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Love’s #749 Westmorland lists CAT Scales on loves.com. Pilot #1132 Brawley and ONE9 #1447 El Centro list CAT Scale on Pilot Flying J location pages. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Dealer sites can keep different store hours than corporate Pilots — call ahead after dark. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>CDFA Imperial public-scales grid (c=13) — WAF-blocked on this compile. Any dedicated walk-up weighmaster house in Imperial Valley with an operator page or ScaleRegistry listing. Livestock policy and published fees everywhere. CAT staffing (store listed 24h ≠ published scale schedule). ONE9 El Centro dealer hours after dark.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/ca/westmorland/loves-travel-stop-westmorland-749">Love’s #749 Westmorland</a> · <a href="https://locations.pilotflyingj.com/us/ca/brawley/234-ben-hulse-hwy">Pilot #1132 Brawley</a> · <a href="https://locations.pilotflyingj.com/us/ca/el-centro/550-wake-ave">ONE9 #1447 El Centro</a> · <a href="https://apps1.cdfa.ca.gov/publicscales/view.aspx?c=13">CDFA Imperial public scales (c=13)</a> (attempted; WAF-blocked this compile) · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished)</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/casa-grande-eloy/">Casa Grande / Eloy / I-10 public scales</a></li>
      <li><a href="/gila-bend-yuma/">Gila Bend / Yuma / I-8 public scales</a></li>
      <li><a href="/coachella/">Coachella Valley / I-10 public scales</a></li>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
      <li><a href="/san-diego/">San Diego County public scales</a></li>
      <li><a href="/ontario/">Ontario / I-10 West public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(imp)




def casa_grande_eloy_body():
    order_cat = [
        "loves-265-eloy",
        "loves-972-eloy",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cge = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cge)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this corridor</h2>
    <p>ScaleRegistry’s public-weighing page lists Colton, Lancaster, Merced, and Selma for California — <strong>no Casa Grande / Eloy / Pinal dedicated house</strong>. Arizona Department of Agriculture publishes weighmaster <em>licensing</em> how-to, not a facility directory. We are not inventing a walk-up house from industrial scale vendors or third-party trucker directories. For Phoenix metro CAT north of here on I-10, use <a href="/phoenix/">Phoenix metro</a>.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Casa Grande · Eloy · I-10 · Pinal County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-10 at Casa Grande and Eloy</h1>
    <p class="lede">Two CAT Scales verified on Love’s <em>own</em> location pages on I-10 in Pinal County, south of Phoenix metro: Love’s #265 Casa Grande / Eloy (I-10 Exit 200 / Sunland Gin Rd) and Love’s #972 Eloy (I-10 Exit 203 / Toltec Rd). No ScaleRegistry dedicated walk-up house here. No Arizona CDFA-equivalent facility grid. For the Maricopa I-10 / Loop 303 CAT cluster, use <a href="/phoenix/">Phoenix metro</a>; for California’s Imperial Valley / Hwy 86 CAT cluster, use <a href="/imperial/">Imperial / Hwy 86</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Pinal County</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Love’s</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Love’s #265 (Casa Grande / Eloy / I-10 Exit 200) and Love’s #972 (Eloy / I-10 Exit 203) each list CAT Scales as a visible amenity on loves.com. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. Arizona weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Arizona ports of entry and ADOT virtual ports / weigh-in-motion sites are commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. Sacaton Rest Area (I-10 between Phoenix and Casa Grande) is an ADOT virtual port for commercial screening. Follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT — Virtual Port Technology</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Casa Grande / Eloy / Pinal with an operator page that sells walk-up weighmaster certificates. For I-8 west (Gila Bend / Yuma CAT cluster), use <a href="/gila-bend-yuma/">Gila Bend / Yuma / I-8</a>. Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/az/eloy/loves-travel-stop-eloy-265">Love’s #265 Casa Grande/Eloy</a> · <a href="https://www.loves.com/locations/az/eloy/loves-travel-stop-eloy-972">Love’s #972 Eloy</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · <a href="https://agriculture.az.gov/weights-measures/licensing/weighmaster">AZ Ag weighmaster licensing</a> · <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT Virtual Port</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
      <li><a href="/tucson-benson/">Tucson / Benson / I-10 public scales</a></li>
      <li><a href="/gila-bend-yuma/">Gila Bend / Yuma / I-8 public scales</a></li>
      <li><a href="/quartzsite-ehrenberg/">Quartzsite / Ehrenberg / I-10 public scales</a></li>
      <li><a href="/kingman/">Kingman / I-40 public scales</a></li>
      <li><a href="/imperial/">Imperial Valley / Hwy 86 public scales</a></li>
      <li><a href="/coachella/">Coachella Valley / I-10 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cge)



def gila_bend_yuma_body():
    order_cat = [
        "loves-296-gila-bend",
        "pilot-1243-gila-bend",
        "loves-349-yuma",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    gby = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(gby)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this corridor</h2>
    <p>ScaleRegistry’s public-weighing page lists Colton, Lancaster, Merced, and Selma for California — <strong>no Gila Bend / Yuma dedicated house</strong>. Arizona Department of Agriculture publishes weighmaster <em>licensing</em> how-to, not a facility directory. We are not inventing a walk-up house from industrial scale vendors or third-party trucker directories. For Phoenix metro CAT northeast of Gila Bend, use <a href="/phoenix/">Phoenix metro</a>. For California’s Imperial Valley / Hwy 86 CAT cluster west of Yuma, use <a href="/imperial/">Imperial / Hwy 86</a>.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Gila Bend · Yuma · I-8 · Maricopa · Yuma County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-8 at Gila Bend and Yuma</h1>
    <p class="lede">Three CAT Scales verified on Love’s and Pilot Flying J <em>own</em> location pages on I-8 west of Phoenix metro: Love’s #296 Gila Bend (I-8 Exit 115 / Pima St), Pilot #1243 Gila Bend (I-8 Exit 119 / Butterfield Trl), and Love’s #349 Yuma (I-8 Exit 3 / Gila Ridge Rd). No ScaleRegistry dedicated walk-up house here. No Arizona CDFA-equivalent facility grid. ONE9 #1244 Gila Bend does not list CAT — omitted. Love’s #286 Quartzsite and the I-10 west cluster live on <a href="/quartzsite-ehrenberg/">Quartzsite / Ehrenberg / I-10</a>, not this I-8 cluster. For Maricopa I-10 / Loop 303 CAT, use <a href="/phoenix/">Phoenix metro</a>; for Imperial Valley / Hwy 86, use <a href="/imperial/">Imperial / Hwy 86</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Maricopa + Yuma Counties</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Love’s and Pilot</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Love’s #296 (Gila Bend / I-8 Exit 115) and Love’s #349 (Yuma / I-8 Exit 3) each list CAT Scales as a visible amenity on loves.com. Pilot #1243 (Gila Bend / I-8 Exit 119) lists CAT Scale among Amenities-item amenities and FAQ confirms a CAT scale. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. Arizona weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Arizona ports of entry and ADOT virtual ports / weigh-in-motion sites are commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. Dateland and other I-8 rest / screening sites are for commercial vehicles. Follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT — Virtual Port Technology</a> · <a href="https://azdot.gov/mvd/services/enforcement/port-entry-locations">ADOT — Port of Entry Locations</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Gila Bend / Yuma with an operator page that sells walk-up weighmaster certificates. Love’s #286 Quartzsite and the I-10 west cluster now live on <a href="/quartzsite-ehrenberg/">Quartzsite / Ehrenberg / I-10</a>. Love’s #722 Mayer / Pilot #1175 Cordes Lakes now live on <a href="/mayer/">Mayer / Cordes Lakes / I-17</a>. Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/az/gila-bend/loves-travel-stop-gila-bend-296">Love’s #296 Gila Bend</a> · <a href="https://locations.pilotflyingj.com/us/az/gila-bend/3006-s-butterfield-trl">Pilot #1243 Gila Bend</a> · <a href="https://www.loves.com/locations/az/yuma/loves-travel-stop-yuma-349">Love’s #349 Yuma</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · <a href="https://agriculture.az.gov/weights-measures/licensing/weighmaster">AZ Ag weighmaster licensing</a> · <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT Virtual Port</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
      <li><a href="/casa-grande-eloy/">Casa Grande / Eloy / I-10 public scales</a></li>
      <li><a href="/quartzsite-ehrenberg/">Quartzsite / Ehrenberg / I-10 public scales</a></li>
      <li><a href="/kingman/">Kingman / I-40 public scales</a></li>
      <li><a href="/imperial/">Imperial Valley / Hwy 86 public scales</a></li>
      <li><a href="/coachella/">Coachella Valley / I-10 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(gby)



def quartzsite_ehrenberg_body():
    order_cat = [
        "ta-tonopah-0225",
        "loves-286-quartzsite",
        "pilot-328-quartzsite",
        "flying-j-608-ehrenberg",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    qe = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(qe)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this corridor</h2>
    <p>ScaleRegistry’s public-weighing page lists Colton, Lancaster, Merced, and Selma for California — <strong>no Tonopah / Quartzsite / Ehrenberg dedicated house</strong>. Arizona Department of Agriculture publishes weighmaster <em>licensing</em> how-to, not a facility directory. The nearest featured dedicated walk-up house is <strong>Blythe Public Scales, LLC</strong> (CDFA Riverside) just across the California line — that listing lives on the <a href="/coachella/">Coachella Valley / I-10</a> page. We are not inventing a walk-up house from industrial scale vendors or third-party trucker directories. For Phoenix metro CAT east of Tonopah, use <a href="/phoenix/">Phoenix metro</a>.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Tonopah · Quartzsite · Ehrenberg · I-10 west · Maricopa · La Paz · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-10 west of Phoenix toward California</h1>
    <p class="lede">Four CAT Scales verified on TA, Love’s, and Pilot Flying J <em>own</em> location pages on I-10 west of Phoenix metro toward the California line: TA #0225 Tonopah (I-10 Exit 103 / 339th Ave), Love’s #286 Quartzsite (I-10 Exit 17 / Quartzsite Blvd), Pilot #328 Quartzsite (I-10/US-95 Exit 17 / Main St), and Flying J #608 Ehrenberg (I-10 Exit 1 / Frontage Road N.). No ScaleRegistry dedicated walk-up house here. No Arizona CDFA-equivalent facility grid. Blythe Public Scales (dedicated) stays on <a href="/coachella/">Coachella Valley / I-10</a> — not double-counted. Love’s #280 Buckeye does not list CAT — omitted. For Maricopa I-10 / Loop 303 CAT east of here, use <a href="/phoenix/">Phoenix metro</a>; for Coachella Valley CAT west of Blythe, use <a href="/coachella/">Coachella Valley / I-10</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Maricopa + La Paz Counties</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at TA / Love’s / Pilot / Flying J</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. TA #0225 (Tonopah / I-10 Exit 103) lists CAT Scale on ta-petro.com. Love’s #286 (Quartzsite / I-10 Exit 17) lists CAT Scales as a visible amenity on loves.com. Pilot #328 (Quartzsite / Exit 17) and Flying J #608 (Ehrenberg / Exit 1) each list CAT Scale among Amenities-item amenities and FAQ confirms a CAT scale. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. Arizona weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Arizona ports of entry and ADOT virtual ports / weigh-in-motion sites are commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT — Virtual Port Technology</a> · <a href="https://azdot.gov/mvd/services/enforcement/port-entry-locations">ADOT — Port of Entry Locations</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Tonopah / Quartzsite / Ehrenberg / La Paz with an operator page that sells walk-up weighmaster certificates. Sunmart #640 Ehrenberg and other third-party CAT pins omitted until an operator own page we treat as primary confirms CAT. Love’s #722 Mayer / Pilot #1175 Cordes Lakes now live on <a href="/mayer/">Mayer / Cordes Lakes / I-17</a>. Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.ta-petro.com/location/az/ta-tonopah/">TA #0225 Tonopah</a> · <a href="https://www.loves.com/locations/az/quartzsite/loves-travel-stop-quartzsite-286">Love’s #286 Quartzsite</a> · <a href="https://locations.pilotflyingj.com/us/az/quartzsite/1201-w-main-st">Pilot #328 Quartzsite</a> · <a href="https://locations.pilotflyingj.com/us/az/ehrenberg/i-10-exit-1-frontage-road-n.">Flying J #608 Ehrenberg</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · <a href="https://agriculture.az.gov/weights-measures/licensing/weighmaster">AZ Ag weighmaster licensing</a> · <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT Virtual Port</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
      <li><a href="/coachella/">Coachella Valley / I-10 public scales</a></li>
      <li><a href="/casa-grande-eloy/">Casa Grande / Eloy / I-10 public scales</a></li>
      <li><a href="/gila-bend-yuma/">Gila Bend / Yuma / I-8 public scales</a></li>
      <li><a href="/kingman/">Kingman / I-40 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(qe)





def kingman_i40_body():
    order_cat = [
        "loves-970-kingman",
        "ta-kingman-0094",
        "flying-j-610-kingman",
        "petro-kingman-0315",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    kng = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(kng)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this corridor</h2>
    <p>ScaleRegistry’s public-weighing page lists Colton, Lancaster, Merced, and Selma for California — <strong>no Kingman / Mohave dedicated house</strong>. Arizona Department of Agriculture publishes weighmaster <em>licensing</em> how-to, not a facility directory. We are not inventing a walk-up house from industrial scale vendors or third-party trucker directories. For Phoenix metro CAT southeast of here, use <a href="/phoenix/">Phoenix metro</a>.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Kingman · I-40 · Mohave County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-40 at Kingman</h1>
    <p class="lede">Four CAT Scales verified on Love’s, TA, Pilot Flying J, and Petro <em>own</em> location pages on I-40 through Kingman in Mohave County: Love’s #970 (I-40 Exit 37 / Griffith Rd), TA #0094 (I-40 Exit 48 / Beale St), Flying J #610 (I-40 Exit 53 / Andy Devine Ave), and Petro #0315 (I-40 Exit 66 / Blake Ranch Rd). No ScaleRegistry dedicated walk-up house here. No Arizona CDFA-equivalent facility grid. Love’s #272 Kingman (Exit 59) does not list CAT on its own page — omitted. For Phoenix metro CAT, use <a href="/phoenix/">Phoenix metro</a>; for I-10 west toward California, use <a href="/quartzsite-ehrenberg/">Quartzsite / Ehrenberg / I-10</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Mohave County</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Love’s / TA / Flying J / Petro</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Love’s #970 (Kingman / I-40 Exit 37) lists CAT Scales as a visible amenity on loves.com. TA #0094 (Exit 48) and Petro #0315 (Exit 66) each list CAT Scale on ta-petro.com. Flying J #610 (Exit 53) lists CAT Scale among Amenities-item amenities and FAQ confirms a CAT scale. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. Arizona weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Arizona ports of entry and ADOT virtual ports / weigh-in-motion sites are commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT — Virtual Port Technology</a> · <a href="https://azdot.gov/mvd/services/enforcement/port-entry-locations">ADOT — Port of Entry Locations</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Kingman / Mohave with an operator page that sells walk-up weighmaster certificates. Love’s #272 Kingman omitted (no CAT on own page). TA Express White Hills / Henderson US-93 now live on <a href="/white-hills/">White Hills / Henderson / US-93</a>. Flagstaff / Winslow / Holbrook I-40 now lives on <a href="/flagstaff-winslow/">Flagstaff / Winslow / I-40</a>. Love’s #722 Mayer / Pilot #1175 Cordes Lakes now live on <a href="/mayer/">Mayer / Cordes Lakes / I-17</a>. Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/az/kingman/loves-travel-stop-kingman-970">Love’s #970 Kingman</a> · <a href="https://www.ta-petro.com/location/az/ta-kingman/">TA #0094 Kingman</a> · <a href="https://locations.pilotflyingj.com/us/az/kingman/3300-e-andy-devine-ave">Flying J #610 Kingman</a> · <a href="https://www.ta-petro.com/location/az/petro-kingman/">Petro #0315 Kingman</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · <a href="https://agriculture.az.gov/weights-measures/licensing/weighmaster">AZ Ag weighmaster licensing</a> · <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT Virtual Port</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
      <li><a href="/quartzsite-ehrenberg/">Quartzsite / Ehrenberg / I-10 public scales</a></li>
      <li><a href="/gila-bend-yuma/">Gila Bend / Yuma / I-8 public scales</a></li>
      <li><a href="/casa-grande-eloy/">Casa Grande / Eloy / I-10 public scales</a></li>
      <li><a href="/tucson-benson/">Tucson / Benson / I-10 public scales</a></li>
      <li><a href="/flagstaff-winslow/">Flagstaff / Winslow / I-40 public scales</a></li>
      <li><a href="/white-hills/">White Hills / Henderson / US-93 public scales</a></li>
      <li><a href="/lake-havasu/">Lake Havasu / I-40 Exit 9 public scales</a></li>
      <li><a href="/las-vegas/">Las Vegas / I-15 public scales</a></li>
      <li><a href="/reno-sparks/">Reno / Sparks / Fernley / I-80 public scales</a></li>
      <li><a href="/mayer/">Mayer / Cordes Lakes / I-17 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(kng)


def tucson_benson_body():
    order_cat = [
        "pilot-593-tucson",
        "pilot-1178-tucson",
        "loves-460-benson",
        "ta-willcox-0226",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    tb = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(tb)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this corridor</h2>
    <p>ScaleRegistry’s public-weighing page lists Colton, Lancaster, Merced, and Selma for California — <strong>no Tucson / Benson / Willcox dedicated house</strong>. Arizona Department of Agriculture publishes weighmaster <em>licensing</em> how-to, not a facility directory. We are not inventing a walk-up house from industrial scale vendors or third-party trucker directories. For Casa Grande / Eloy CAT west of here on I-10, use <a href="/casa-grande-eloy/">Casa Grande / Eloy / I-10</a>; for Phoenix metro, use <a href="/phoenix/">Phoenix metro</a>.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Tucson · Benson · Willcox · I-10 · Pima · Cochise · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-10 from Tucson to Willcox</h1>
    <p class="lede">Four CAT Scales verified on Pilot Flying J, Love’s, and TA <em>own</em> location pages on I-10 south/east of Phoenix through Tucson, Benson, and Willcox: Pilot #593 Tucson (I-10 Exit 268 / Travel Plaza Way), Pilot Express #1178 Tucson (I-10 Exit 273 / Rita Rd), Love’s #460 Benson (I-10 Exit 302 / Highway 90), and TA #0226 Willcox (I-10 Exit 340 / Fort Grant Rd). No ScaleRegistry dedicated walk-up house here. No Arizona CDFA-equivalent facility grid. For Casa Grande / Eloy west on I-10, use <a href="/casa-grande-eloy/">Casa Grande / Eloy / I-10</a>; for Phoenix metro CAT, use <a href="/phoenix/">Phoenix metro</a>; for Kingman / I-40, use <a href="/kingman/">Kingman / I-40</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Pima · Cochise County</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Pilot / Love’s / TA</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Pilot #593 (Tucson / I-10 Exit 268) and Pilot Express #1178 (Tucson / I-10 Exit 273) each list CAT Scale among Amenities-item amenities and FAQ confirms a CAT scale. Love’s #460 Benson (Exit 302) lists CAT Scales as a visible amenity on loves.com. TA #0226 Willcox (Exit 340) lists CAT Scale on ta-petro.com. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. Arizona weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Arizona ports of entry and ADOT virtual ports / weigh-in-motion sites are commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide. San Simon POE sits east of Willcox on I-10.</p>
    <p class="cite">Source: <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT — Virtual Port Technology</a> · <a href="https://azdot.gov/mvd/services/enforcement/port-entry-locations">ADOT — Port of Entry Locations</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Tucson / Benson / Willcox / Pima / Cochise with an operator page that sells walk-up weighmaster certificates. Flagstaff / Winslow / Holbrook I-40 now lives on <a href="/flagstaff-winslow/">Flagstaff / Winslow / I-40</a>. TA Express White Hills / Henderson US-93 now live on <a href="/white-hills/">White Hills / Henderson / US-93</a>. Love’s #722 Mayer / Pilot #1175 Cordes Lakes now live on <a href="/mayer/">Mayer / Cordes Lakes / I-17</a>. Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/az/tucson/5570-e-travel-plaza-way">Pilot #593 Tucson</a> · <a href="https://locations.pilotflyingj.com/us/az/tucson/9255-s-rita-rd">Pilot Express #1178 Tucson</a> · <a href="https://www.loves.com/locations/az/benson/loves-travel-stop-benson-460">Love’s #460 Benson</a> · <a href="https://www.ta-petro.com/location/az/ta-willcox/">TA #0226 Willcox</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · <a href="https://agriculture.az.gov/weights-measures/licensing/weighmaster">AZ Ag weighmaster licensing</a> · <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT Virtual Port</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/belen-truth-or-consequences/">Belen / Truth or Consequences / I-25 (NM) public scales</a></li>
      <li><a href="/las-cruces-deming-lordsburg/">Las Cruces / Deming / Lordsburg / I-10 (NM) public scales</a></li>
      <li><a href="/casa-grande-eloy/">Casa Grande / Eloy / I-10 public scales</a></li>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
      <li><a href="/kingman/">Kingman / I-40 public scales</a></li>
      <li><a href="/flagstaff-winslow/">Flagstaff / Winslow / I-40 public scales</a></li>
      <li><a href="/gila-bend-yuma/">Gila Bend / Yuma / I-8 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(tb)




def flagstaff_winslow_body():
    order_cat = [
        "loves-553-williams",
        "pilot-180-bellemont",
        "loves-971-winslow",
        "flying-j-612-winslow",
        "ta-holbrook-0246",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    fw = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(fw)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this corridor</h2>
    <p>ScaleRegistry’s public-weighing page lists Colton, Lancaster, Merced, and Selma for California — <strong>no Flagstaff / Bellemont / Winslow / Holbrook dedicated house</strong>. Arizona Department of Agriculture publishes weighmaster <em>licensing</em> how-to, not a facility directory. We are not inventing a walk-up house from industrial scale vendors or third-party trucker directories. For Kingman / I-40 west of here, use <a href="/kingman/">Kingman / I-40</a>; for Phoenix metro, use <a href="/phoenix/">Phoenix metro</a>.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Williams · Bellemont · Flagstaff · Winslow · Holbrook · I-40 · Coconino · Navajo · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-40 from Williams to Holbrook</h1>
    <p class="lede">Five CAT Scales verified on Love’s, Pilot Flying J, and TA <em>own</em> location pages on I-40 through Williams, Bellemont (Flagstaff), Winslow, and Holbrook: Love’s #553 Williams (I-40 Exit 163 / Grand Canyon Blvd), Pilot #180 Bellemont (I-40 Exit 185), Love’s #971 Winslow (I-40 Exit 255 / Transcon Ln), Flying J #612 Winslow (I-40 Exit 255 / Transcon Ln), and TA #0246 Holbrook (I-40 Exit 283 / Express Drive). No ScaleRegistry dedicated walk-up house here. No Arizona CDFA-equivalent facility grid. ONE9 Ash Fork and TA Ash Fork do not list CAT on their own pages — omitted. Distinct from Love’s #652 Williams, CA on <a href="/sacramento/">Sacramento approaches</a>. For Kingman / I-40 west, use <a href="/kingman/">Kingman / I-40</a>; for Phoenix metro CAT, use <a href="/phoenix/">Phoenix metro</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Coconino · Navajo County</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Love’s / Pilot / Flying J / TA</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Love’s #553 Williams (I-40 Exit 163) and Love’s #971 Winslow (Exit 255) each list CAT Scales as a visible amenity on loves.com (fieldValue true). Pilot #180 Bellemont (Exit 185) and Flying J #612 Winslow (Exit 255) each list CAT Scale among Amenities-item amenities and FAQ confirms a CAT scale. TA #0246 Holbrook (Exit 283) lists CAT Scale on ta-petro.com. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. Arizona weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Arizona ports of entry and ADOT virtual ports / weigh-in-motion sites are commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT — Virtual Port Technology</a> · <a href="https://azdot.gov/mvd/services/enforcement/port-entry-locations">ADOT — Port of Entry Locations</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Flagstaff / Bellemont / Winslow / Holbrook / Coconino / Navajo with an operator page that sells walk-up weighmaster certificates. ONE9 Ash Fork and TA Ash Fork omitted (no CAT on own pages). TA Express White Hills / Henderson US-93 now live on <a href="/white-hills/">White Hills / Henderson / US-93</a>. Love’s #722 Mayer / Pilot #1175 Cordes Lakes now live on <a href="/mayer/">Mayer / Cordes Lakes / I-17</a>. Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/az/williams/loves-travel-stop-williams-553">Love’s #553 Williams</a> · <a href="https://locations.pilotflyingj.com/us/az/bellemont/12500-w-i-40">Pilot #180 Bellemont</a> · <a href="https://www.loves.com/locations/az/winslow/loves-travel-stop-winslow-971">Love’s #971 Winslow</a> · <a href="https://locations.pilotflyingj.com/us/az/winslow/400-transcon-ln">Flying J #612 Winslow</a> · <a href="https://www.ta-petro.com/location/az/ta-holbrook/">TA #0246 Holbrook</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · <a href="https://agriculture.az.gov/weights-measures/licensing/weighmaster">AZ Ag weighmaster licensing</a> · <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT Virtual Port</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/gallup-milan/">Gallup / Jamestown / Milan / I-40 (NM) public scales</a></li>
      <li><a href="/albuquerque/">Albuquerque / I-40 · I-25 (NM) public scales</a></li>
      <li><a href="/moriarty-santa-rosa/">Moriarty / Santa Rosa / I-40 (NM) public scales</a></li>
      <li><a href="/tucumcari-glenrio/">Tucumcari / Glenrio / I-40 (NM) public scales</a></li>
      <li><a href="/las-cruces-deming-lordsburg/">Las Cruces / Deming / Lordsburg / I-10 (NM) public scales</a></li>
      <li><a href="/mayer/">Mayer / Cordes Lakes / I-17 public scales</a></li>
      <li><a href="/white-hills/">White Hills / Henderson / US-93 public scales</a></li>
      <li><a href="/lake-havasu/">Lake Havasu / I-40 Exit 9 public scales</a></li>
      <li><a href="/las-vegas/">Las Vegas / I-15 public scales</a></li>
      <li><a href="/reno-sparks/">Reno / Sparks / Fernley / I-80 public scales</a></li>
      <li><a href="/kingman/">Kingman / I-40 public scales</a></li>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
      <li><a href="/tucson-benson/">Tucson / Benson / I-10 public scales</a></li>
      <li><a href="/quartzsite-ehrenberg/">Quartzsite / Ehrenberg / I-10 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(fw)


def mayer_i17_body():
    order_cat = [
        "pilot-1175-mayer",
        "loves-722-mayer",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    myr = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(myr)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this corridor</h2>
    <p>ScaleRegistry’s public-weighing page lists Colton, Lancaster, Merced, and Selma for California — <strong>no Mayer / Cordes Lakes / Yavapai dedicated house</strong>. Arizona Department of Agriculture publishes weighmaster <em>licensing</em> how-to, not a facility directory. We are not inventing a walk-up house from industrial scale vendors or third-party trucker directories. For Phoenix metro CAT south of here on I-17, use <a href="/phoenix/">Phoenix metro</a>; for Flagstaff / Winslow / I-40 north of here, use <a href="/flagstaff-winslow/">Flagstaff / Winslow / I-40</a>.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Mayer · Cordes Lakes · I-17 · Yavapai County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-17 at Mayer / Cordes Lakes</h1>
    <p class="lede">Two CAT Scales verified on Pilot Flying J and Love’s <em>own</em> location pages on I-17 between Phoenix and Flagstaff at Cordes Lakes / Mayer: Pilot #1175 (I-17 Exit 262 / Cordes Lake Rd) and Love’s #722 (I-17 Exit 263 / Arcosanti Rd). No ScaleRegistry dedicated walk-up house here. No Arizona CDFA-equivalent facility grid. This is the mid-corridor I-17 CAT pair long deferred until a second own-page CAT partner verified. For Phoenix metro CAT south on I-17 / I-10, use <a href="/phoenix/">Phoenix metro</a>; for Flagstaff / Winslow / Holbrook on I-40, use <a href="/flagstaff-winslow/">Flagstaff / Winslow / I-40</a>; for Kingman / I-40, use <a href="/kingman/">Kingman / I-40</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Yavapai County</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Pilot / Love’s</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Pilot #1175 (Mayer / Cordes Lakes / I-17 Exit 262) lists CAT Scale among Amenities-item amenities and FAQ confirms a CAT scale. Love’s #722 Mayer (Exit 263 / Arcosanti Rd) lists CAT Scales as a visible amenity on loves.com (fieldValue true). 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. Arizona weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Arizona ports of entry and ADOT virtual ports / weigh-in-motion sites are commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide. Sunset Point Rest Area on I-17 is not a ticket shop.</p>
    <p class="cite">Source: <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT — Virtual Port Technology</a> · <a href="https://azdot.gov/mvd/services/enforcement/port-entry-locations">ADOT — Port of Entry Locations</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Mayer / Cordes Lakes / Camp Verde / Black Canyon City / Yavapai with an operator page that sells walk-up weighmaster certificates. Other I-17 CAT stops north toward Flagstaff or south toward Phoenix whose own pages list CAT — not third-party directories. Love’s #381 Black Canyon City not confirmed for CAT on an operator page we treat as primary. TA Express White Hills / Henderson US-93 now live on <a href="/white-hills/">White Hills / Henderson / US-93</a>. Lake Havasu I-40 Exit 9 CAT pair (Pilot #211 + Love’s #386) now live on <a href="/lake-havasu/">Lake Havasu / I-40 Exit 9</a>. Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/az/mayer/14905-cordes-lake-road">Pilot #1175 Mayer</a> · <a href="https://www.loves.com/locations/az/mayer/loves-travel-stop-mayer-722">Love’s #722 Mayer</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · <a href="https://agriculture.az.gov/weights-measures/licensing/weighmaster">AZ Ag weighmaster licensing</a> · <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT Virtual Port</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
      <li><a href="/flagstaff-winslow/">Flagstaff / Winslow / I-40 public scales</a></li>
      <li><a href="/kingman/">Kingman / I-40 public scales</a></li>
      <li><a href="/white-hills/">White Hills / Henderson / US-93 public scales</a></li>
      <li><a href="/lake-havasu/">Lake Havasu / I-40 Exit 9 public scales</a></li>
      <li><a href="/las-vegas/">Las Vegas / I-15 public scales</a></li>
      <li><a href="/reno-sparks/">Reno / Sparks / Fernley / I-80 public scales</a></li>
      <li><a href="/quartzsite-ehrenberg/">Quartzsite / Ehrenberg / I-10 public scales</a></li>
      <li><a href="/tucson-benson/">Tucson / Benson / I-10 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(myr)




def white_hills_us93_body():
    order_cat = [
        "ta-white-hills-0292",
        "ta-henderson-0969",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    wh = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(wh)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this corridor</h2>
    <p>ScaleRegistry’s public-weighing page lists Colton, Lancaster, Merced, and Selma for California — <strong>no White Hills / Henderson / Mohave / Clark dedicated house</strong>. Arizona Department of Agriculture publishes weighmaster <em>licensing</em> how-to, not a facility directory. Nevada has no ScaleRegistry dedicated house used here. We are not inventing a walk-up house from industrial scale vendors or third-party trucker directories. For Kingman / I-40 east of White Hills, use <a href="/kingman/">Kingman / I-40</a>; for Phoenix metro, use <a href="/phoenix/">Phoenix metro</a>.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">White Hills · Henderson · US-93 · I-11 · Mohave · Clark · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on US-93 / I-11 toward Las Vegas</h1>
    <p class="lede">Two CAT Scales verified on TravelCenters of America <em>own</em> location pages on the US-93 / I-11 Vegas-approach corridor: TA Express White Hills #0292 (US-93 mile marker 29, Mohave County AZ) and TA Express Henderson #0969 (I-11 Exit 15A / Railroad Pass, Clark County NV). No ScaleRegistry dedicated walk-up house here. No Arizona CDFA-equivalent facility grid. This is the northbound US-93 pair long deferred until both own-page CAT partners verified. For Kingman / I-40, use <a href="/kingman/">Kingman / I-40</a>; for Mayer / Cordes Lakes / I-17, use <a href="/mayer/">Mayer / Cordes Lakes / I-17</a>; for Flagstaff / Winslow / I-40, use <a href="/flagstaff-winslow/">Flagstaff / Winslow / I-40</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Mohave · Clark County</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at TA Express</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. TA Express White Hills #0292 (US-93 MM 29) and TA Express Henderson #0969 (I-11 Exit 15A / Railroad Pass) each list CAT Scale on ta-petro.com. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. Arizona and Nevada weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Arizona and Nevada ports of entry and highway weigh / weigh-in-motion sites are commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT — Virtual Port Technology</a> · <a href="https://azdot.gov/mvd/services/enforcement/port-entry-locations">ADOT — Port of Entry Locations</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in White Hills / Dolan Springs / Boulder City / Henderson / Mohave / Clark with an operator page that sells walk-up weighmaster certificates. Lake Havasu I-40 Exit 9 CAT pair (Pilot #211 + Love’s #386) now live on <a href="/lake-havasu/">Lake Havasu / I-40 Exit 9</a>. Pilot Willow Beach #1234 amenities omit CAT — omitted. Love’s #381 Black Canyon City not confirmed for CAT on an operator page we treat as primary. Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.ta-petro.com/location/az/ta-express-white-hills/">TA Express White Hills #0292</a> · <a href="https://www.ta-petro.com/location/nv/ta-express-henderson/">TA Express Henderson #0969</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · <a href="https://agriculture.az.gov/weights-measures/licensing/weighmaster">AZ Ag weighmaster licensing</a> · <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT Virtual Port</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/kingman/">Kingman / I-40 public scales</a></li>
      <li><a href="/lake-havasu/">Lake Havasu / I-40 Exit 9 public scales</a></li>
      <li><a href="/las-vegas/">Las Vegas / I-15 public scales</a></li>
      <li><a href="/reno-sparks/">Reno / Sparks / Fernley / I-80 public scales</a></li>
      <li><a href="/mayer/">Mayer / Cordes Lakes / I-17 public scales</a></li>
      <li><a href="/flagstaff-winslow/">Flagstaff / Winslow / I-40 public scales</a></li>
      <li><a href="/quartzsite-ehrenberg/">Quartzsite / Ehrenberg / I-10 public scales</a></li>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(wh)

def lake_havasu_i40_body():
    order_cat = [
        "pilot-lake-havasu-211",
        "loves-lake-havasu-386",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    lh = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(lh)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house at Lake Havasu</h2>
    <p>ScaleRegistry’s public-weighing page lists Colton, Lancaster, Merced, and Selma for California — <strong>no Lake Havasu City / Mohave County dedicated house</strong>. Arizona Department of Agriculture publishes weighmaster <em>licensing</em> how-to, not a facility directory. We are not inventing a walk-up house from industrial scale vendors or third-party trucker directories. For Kingman and the I-40 stops east of here, use <a href="/kingman/">Kingman / I-40</a>; for Quartzsite and I-10, use <a href="/quartzsite-ehrenberg/">Quartzsite / Ehrenberg / I-10</a>.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Lake Havasu City · I-40 Exit 9 · AZ-95 · Mohave County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales at Lake Havasu / I-40 Exit 9</h1>
    <p class="lede">Two CAT Scales verified on the operators’ <em>own</em> location pages at the I-40 / AZ-95 junction (Exit 9) north of Lake Havasu City: Pilot Travel Center #211 and Love’s Travel Stop #386. Handy for boat trailers, RVs, and toy haulers heading to the lake, and for U-Haul or PPM moves crossing the Colorado River on I-40. No ScaleRegistry dedicated walk-up house here and no Arizona CDFA-equivalent facility grid. For Kingman / I-40 east, use <a href="/kingman/">Kingman / I-40</a>; for Needles and the California side, use <a href="/i-15/">I-15 / High Desert</a> or <a href="/mojave/">Mojave / Hwy 58</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Mohave County</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales at Pilot and Love’s</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Pilot #211 (14750 AZ-95) lists CAT Scale and answers yes to “has a CAT scale”; Love’s #386 (14875 AZ Hwy-95) lists CAT Scales among Select Amenities. Both sit on AZ-95 at I-40 Exit 9. 2,000 lb floor. No corner weights. Boat trailers: weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Arizona weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Arizona ports of entry and highway weigh / weigh-in-motion sites on I-40 are commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT — Virtual Port Technology</a> · <a href="https://azdot.gov/mvd/services/enforcement/port-entry-locations">ADOT — Port of Entry Locations</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house or certified public scale in Lake Havasu City, Parker, or Mohave County with an operator page that sells walk-up weighmaster certificates. Any in-town Lake Havasu City scale south of the I-40 junction. Livestock policy at both stops. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/az/lake-havasu-city/14750-az-95">Pilot #211 Lake Havasu City</a> · <a href="https://www.loves.com/locations/az/lake-havasu-city/loves-travel-stop-lake-havasu-city-386">Love’s #386 Lake Havasu City</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · <a href="https://agriculture.az.gov/weights-measures/licensing/weighmaster">AZ Ag weighmaster licensing</a> · <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">ADOT Virtual Port</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/kingman/">Kingman / I-40 public scales</a></li>
      <li><a href="/white-hills/">White Hills / Henderson / US-93 public scales</a></li>
      <li><a href="/quartzsite-ehrenberg/">Quartzsite / Ehrenberg / I-10 public scales</a></li>
      <li><a href="/flagstaff-winslow/">Flagstaff / Winslow / I-40 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(lh)


def las_vegas_i15_body():
    order_cat = [
        "flying-j-jean-513",
        "ta-las-vegas-0108",
        "pilot-north-las-vegas-341",
        "petro-north-las-vegas-0331",
        "loves-las-vegas-340",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    lv = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(lv)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Las Vegas</h2>
    <p>ScaleRegistry’s public-weighing page lists Colton, Lancaster, Merced, and Selma for California — <strong>no Las Vegas / Clark County dedicated walk-up house</strong>. Nevada does not publish a CDFA-style public-scale grid we can cite. We are not inventing a walk-up house from industrial scale vendors, recyclers, or third-party trucker directories. Every stop below is a CAT Scale at a truck stop, verified on the operator’s own page.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Las Vegas · North Las Vegas · Primm · Apex · I-15 · Clark County NV · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in Las Vegas / I-15</h1>
    <p class="lede">Five CAT Scales verified on the operators’ <em>own</em> location pages along I-15 through the Las Vegas valley, south to north: Flying J #513 at Primm (Exit 1), TA Las Vegas #0108 (Blue Diamond, Exit 33), Pilot #341 North Las Vegas (Craig Rd, Exit 48), Petro North Las Vegas #0331 (Speedway Blvd, Exit 54), and Love’s #340 at Apex (Exit 64). Useful for U-Haul and PPM moves into or out of Vegas, RVs and toy haulers heading to Lake Mead or the desert, and horse trailers on I-15. For the US-93 / I-11 approach from Arizona (TA Express Henderson), use <a href="/white-hills/">White Hills / Henderson / US-93</a>; for Barstow and the California side of I-15, use <a href="/i-15/">I-15 / High Desert</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Clark County NV</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-15 through Las Vegas</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Flying J #513 and Pilot #341 list CAT Scale in their own amenities (Pilot #341 also answers yes to “has a CAT scale”); TA #0108 and Petro #0331 list CAT Scale on TA Petro’s own pages; Love’s #340 lists CAT Scales among amenities. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Nevada weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Highway weigh / commercial-enforcement sites on I-15 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house or certified public scale in Las Vegas, Henderson, or Clark County with an operator page that sells walk-up weighmaster certificates. Pilot-family stops whose own amenities list omits CAT were left off: ONE9 #1395 Jean (Exit 12), ONE9 #1488 Cheyenne Ave, ONE9 #1492 Apex (Exit 58), ONE9 #1477 Moapa, and Flying J #1171 Mesquite (re-checked 8 Oct 2026 — amenities still omit CAT; nearest verified corridor north is <a href="/st-george-cedar-city/">St. George / Cedar City / I-15</a>). Petro Henderson (I-11 Exit 15A) does not list CAT on its own page; TA Express Henderson does and stays on <a href="/white-hills/">White Hills / Henderson / US-93</a>. Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/nv/jean/115-west-primm-blvd.">Flying J #513 Jean</a> · <a href="https://www.ta-petro.com/location/nv/ta-las-vegas/">TA Las Vegas #0108</a> · <a href="https://locations.pilotflyingj.com/us/nv/north-las-vegas/3812-e-craig-rd">Pilot #341 North Las Vegas</a> · <a href="https://www.ta-petro.com/location/nv/petro-north-las-vegas/">Petro North Las Vegas #0331</a> · <a href="https://www.loves.com/locations/nv/las-vegas/loves-travel-stop-las-vegas-340">Love’s #340 Las Vegas</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/st-george-cedar-city/">St. George / Cedar City / I-15 public scales</a></li>
      <li><a href="/fillmore-nephi/">Fillmore / Nephi / I-15 public scales</a></li>
      <li><a href="/springville-salt-lake/">Springville / Salt Lake / I-15 public scales</a></li>
      <li><a href="/brigham-ogden/">Brigham / Ogden / I-15 public scales</a></li>
      <li><a href="/mccammon-idaho-falls/">McCammon / Idaho Falls / I-15 public scales</a></li>
      <li><a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84 public scales</a></li>
      <li><a href="/twin-falls-burley/">Twin Falls / Burley / I-84 public scales</a></li>
      <li><a href="/white-hills/">White Hills / Henderson / US-93 public scales</a></li>
      <li><a href="/reno-sparks/">Reno / Sparks / Fernley / I-80 public scales</a></li>
      <li><a href="/i-15/">I-15 / High Desert public scales</a></li>
      <li><a href="/kingman/">Kingman / I-40 public scales</a></li>
      <li><a href="/lake-havasu/">Lake Havasu / I-40 Exit 9 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(lv)


def reno_sparks_i80_body():
    order_cat = [
        "ta-sparks-0172",
        "petro-sparks-0338",
        "one9-sparks-usa-pkwy-1359",
        "pilot-fernley-340",
        "flying-j-fernley-1005",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    rno = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(rno)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Reno / Sparks</h2>
    <p>Nevada does not publish a CDFA-style public-scale grid we can cite, and ScaleRegistry’s public-weighing page lists no Reno-area walk-up house. We are not inventing one from industrial scale vendors, recyclers, landfill gate scales, or third-party trucker directories. Every stop below is a CAT Scale at a truck stop, verified on the operator’s own page.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Reno · Sparks · USA Parkway · Fernley · I-80 · Washoe, Storey &amp; Lyon Counties NV · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in Reno / Sparks / Fernley (I-80)</h1>
    <p class="lede">Five CAT Scales verified on the operators’ <em>own</em> location pages along I-80 east of Reno, west to east: TA Sparks #0172 (McCarran, Exit 19), Petro Sparks #0338 (Greg St, Exit 21), ONE9 #1359 at USA Parkway (Exit 32), Pilot #340 Fernley (Exit 46), and Flying J #1005 Fernley (Exit 48). Useful for U-Haul and PPM moves into or out of Reno, RVs and toy haulers headed for Tahoe, Pyramid Lake or the Black Rock Desert, and horse trailers on I-80 or US-95A. Coming over Donner from Sacramento, the last CAT stops on the California side are on <a href="/sacramento/">Sacramento approaches</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Washoe, Storey &amp; Lyon Counties NV</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-80 through Reno, Sparks and Fernley</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. TA #0172 and Petro #0338 list CAT Scale on TA Petro’s own pages; ONE9 #1359, Pilot #340 and Flying J #1005 list CAT Scale in their own amenities and answer yes to “has a CAT scale”. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Nevada weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Highway weigh / commercial-enforcement sites on I-80 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house or certified public scale in Reno, Sparks, Carson City, or Washoe County with an operator page that sells walk-up weighmaster certificates. Love’s locations in northern Nevada were not confirmed on Love’s own pages tonight. Carson City / US-395 and Truckee have no own-page CAT stop listed here yet. Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.ta-petro.com/location/nv/ta-sparks/">TA Sparks #0172</a> · <a href="https://www.ta-petro.com/location/nv/petro-sparks/">Petro Sparks #0338</a> · <a href="https://locations.pilotflyingj.com/us/nv/sparks/400-usa-parkway-(hwy-439)">ONE9 #1359 Sparks</a> · <a href="https://locations.pilotflyingj.com/us/nv/fernley/465-pilot-rd">Pilot #340 Fernley</a> · <a href="https://locations.pilotflyingj.com/us/nv/fernley/480-truck-inn-way">Flying J #1005 Fernley</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/sacramento/">Sacramento approaches public scales</a></li>
      <li><a href="/elko-winnemucca/">Winnemucca / Elko / Wells / I-80 public scales</a></li>
      <li><a href="/las-vegas/">Las Vegas / I-15 public scales</a></li>
      <li><a href="/weed-yreka/">Weed / Yreka / I-5 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(rno)


def elko_winnemucca_i80_body():
    order_cat = [
        "ta-mill-city-0181",
        "pilot-winnemucca-485",
        "flying-j-winnemucca-770",
        "one9-carlin-387",
        "petro-wells-0392",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    elk = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(elk)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house between Fernley and Wendover</h2>
    <p>Nevada does not publish a CDFA-style public-scale grid we can cite, and ScaleRegistry’s public-weighing page lists no walk-up house in Pershing, Humboldt or Elko County. We are not inventing one from mine-site scales, feed yards, recyclers, landfill gate scales, or third-party trucker directories. Every stop below is a CAT Scale at a truck stop, verified on the operator’s own page.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Mill City · Winnemucca · Carlin · Elko · Wells · I-80 · Pershing, Humboldt &amp; Elko Counties NV · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in Winnemucca / Elko / Wells (I-80)</h1>
    <p class="lede">Five CAT Scales verified on the operators’ <em>own</em> location pages along I-80 across northeastern Nevada, west to east: TA Mill City #0181 (Exit 151/149), Pilot #485 Winnemucca (Exit 173), Flying J #770 Winnemucca (Exit 176), ONE9 #387 Carlin (Exit 280, about 22 miles west of Elko), and Petro Wells #0392 (Exit 352A at US-93). Stops are far apart out here, so plan your weigh before you leave town. Useful for U-Haul and PPM moves on the I-80 run between Reno and Salt Lake City, RVs and toy haulers headed for the Ruby Mountains or Jarbidge, and horse and stock trailers on US-95 or US-93. Heading west, the next CAT stops are on <a href="/reno-sparks/">Reno / Sparks / Fernley</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Pershing, Humboldt &amp; Elko Counties NV</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-80 through Winnemucca, Carlin and Wells</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. TA Mill City #0181 and Petro Wells #0392 list CAT Scale on TA Petro’s own pages; Pilot #485, Flying J #770 and ONE9 #387 list CAT Scale in their own amenities and answer yes to “has a CAT scale”. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Nevada weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Highway weigh / commercial-enforcement sites on I-80 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Winnemucca, Elko or Wells with an operator page that sells walk-up weighmaster certificates. Flying J #692 Wells and Pilot #147 West Wendover answer yes to “has a CAT scale” in their FAQ, but their visible amenities lists did not show CAT Scale tonight, so they are held back until that matches. TA Express Carlin #0975 and TA Express Wendover #0458 do not list a CAT Scale on TA’s own pages. No own-page CAT found in the city of Elko itself. Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.ta-petro.com/location/nv/ta-mill-city/">TA Mill City #0181</a> · <a href="https://locations.pilotflyingj.com/us/nv/winnemucca/5625-w-winnemucca-blvd">Pilot #485 Winnemucca</a> · <a href="https://locations.pilotflyingj.com/us/nv/winnemucca/1880-w-winnemucca-blvd">Flying J #770 Winnemucca</a> · <a href="https://locations.pilotflyingj.com/us/nv/carlin/791-10th-st">ONE9 #387 Carlin</a> · <a href="https://www.ta-petro.com/location/nv/petro-wells/">Petro Wells #0392</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/reno-sparks/">Reno / Sparks / Fernley / I-80 public scales</a></li>
      <li><a href="/las-vegas/">Las Vegas / I-15 public scales</a></li>
      <li><a href="/sacramento/">Sacramento approaches public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(elk)



def st_george_cedar_city_i15_body():
    order_cat = [
        "pilot-st-george-775",
        "loves-cedar-city-335",
        "ta-express-parowan-0186",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    sgc = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(sgc)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house between Mesquite and Parowan</h2>
    <p>Utah and Nevada do not publish a CDFA-style public-scale grid we can cite for this corridor, and ScaleRegistry’s public-weighing page lists no walk-up house in Washington or Iron County UT. We are not inventing one from industrial scale vendors, recyclers, landfill gate scales, or third-party trucker directories. Every stop below is a CAT Scale at a truck stop, verified on the operator’s own page.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">St. George · Cedar City · Parowan · I-15 · Washington &amp; Iron Counties UT · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in St. George / Cedar City (I-15)</h1>
    <p class="lede">Three CAT Scales verified on the operators’ <em>own</em> location pages along I-15 through southwestern Utah, south to north: Pilot #775 Saint George (Exit 4), Love’s #335 Cedar City (Exit 62), and TA Express Parowan #0186 (Exit 78). Useful for U-Haul and PPM moves between Las Vegas and Salt Lake City, RVs and toy haulers headed for Zion, Cedar Breaks or Brian Head, and horse trailers on I-15. Heading southwest toward Las Vegas, the next verified CAT cluster is on <a href="/las-vegas/">Las Vegas / I-15</a> (Flying J Mesquite #1171 still omits CAT on its own amenities list, so it is not listed here).</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Washington &amp; Iron Counties UT</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-15 through St. George, Cedar City and Parowan</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Pilot #775 lists CAT Scale in its own amenities and answers yes to “has a CAT scale”; Love’s #335 lists CAT Scales among amenities; TA Express Parowan #0186 lists CAT Scale on TA Petro’s own page. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Utah weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Highway weigh / commercial-enforcement sites on I-15 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in St. George, Cedar City or Washington/Iron County with an operator page that sells walk-up weighmaster certificates. Flying J Dealer #1171 Mesquite (I-15 Exit 118) and Flying J Dealer #509 Beaver (I-15 Exit 112) still omit CAT Scale from their visible amenities lists — held back (same FAQ-yes / amenities-omit pattern as Wells/Wendover). No Love’s own-page CAT confirmed at Littlefield / Beaver Dam AZ or Hurricane UT. North of Parowan, Love’s #835 Fillmore and Flying J #743 Nephi now ship on <a href="/fillmore-nephi/">Fillmore / Nephi / I-15</a>. Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/ut/saint-george/2841-s-60-e">Pilot #775 Saint George</a> · <a href="https://www.loves.com/locations/ut/cedar-city/loves-travel-stop-cedar-city-335">Love’s #335 Cedar City</a> · <a href="https://www.ta-petro.com/location/ut/ta-express-parowan/">TA Express Parowan #0186</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/las-vegas/">Las Vegas / I-15 public scales</a></li>
      <li><a href="/white-hills/">White Hills / Henderson / US-93 public scales</a></li>
      <li><a href="/flagstaff-winslow/">Flagstaff / Winslow / I-40 public scales</a></li>
      <li><a href="/fillmore-nephi/">Fillmore / Nephi / I-15 public scales</a></li>
      <li><a href="/springville-salt-lake/">Springville / Salt Lake / I-15 public scales</a></li>
      <li><a href="/brigham-ogden/">Brigham / Ogden / I-15 public scales</a></li>
      <li><a href="/mccammon-idaho-falls/">McCammon / Idaho Falls / I-15 public scales</a></li>
      <li><a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84 public scales</a></li>
      <li><a href="/twin-falls-burley/">Twin Falls / Burley / I-84 public scales</a></li>
      <li><a href="/i-15/">I-15 / High Desert public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(sgc)


def fillmore_nephi_i15_body():
    order_cat = [
        "loves-fillmore-835",
        "flying-j-nephi-743",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    fn = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(fn)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house between Parowan and Nephi</h2>
    <p>Utah does not publish a CDFA-style public-scale grid we can cite for this corridor, and ScaleRegistry’s public-weighing page lists no walk-up house in Millard or Juab County UT. We are not inventing one from industrial scale vendors, recyclers, landfill gate scales, or third-party trucker directories. Every stop below is a CAT Scale at a truck stop, verified on the operator’s own page.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Fillmore · Nephi · I-15 · Millard &amp; Juab Counties UT · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in Fillmore / Nephi (I-15)</h1>
    <p class="lede">Two CAT Scales verified on the operators’ <em>own</em> location pages along I-15 through mid-Utah, south to north: Love’s #835 Fillmore (Exit 163) and Flying J #743 Nephi (Exit 222). Useful for U-Haul and PPM moves between southwestern Utah and the Salt Lake valley, RVs headed for Fish Lake / Capitol Reef approaches, and horse trailers on I-15. Heading southwest, the previous verified cluster is on <a href="/st-george-cedar-city/">St. George / Cedar City / I-15</a> (Parowan Exit 78). Heading northeast into the Wasatch Front, see <a href="/springville-salt-lake/">Springville / Salt Lake / I-15</a>. Flying J Beaver #509, TA Fillmore #0519, Flying J Scipio #510, ONE9 Fillmore #1479, Flying J Richfield #773, and TA Express Salina still omit CAT from their own amenities lists — held back.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Millard &amp; Juab Counties UT</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-15 through Fillmore and Nephi</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Love’s #835 lists CAT Scales among amenities; Flying J #743 lists CAT Scale in its own amenities and answers yes to “has a CAT scale”. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Utah weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Highway weigh / commercial-enforcement sites on I-15 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Fillmore, Nephi or Millard/Juab County with an operator page that sells walk-up weighmaster certificates. Flying J Dealer #509 Beaver (I-15 Exit 112), TA Fillmore #0519 (same Exit 163 cluster as Love’s), Flying J Dealer #510 Scipio, ONE9 #1479 Fillmore, Flying J #773 Richfield, and TA Express Salina still omit CAT Scale from their visible amenities lists — held back. Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/ut/fillmore/loves-travel-stop-fillmore-835">Love’s #835 Fillmore</a> · <a href="https://locations.pilotflyingj.com/us/ut/nephi/1597-s-main-st">Flying J #743 Nephi</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/springville-salt-lake/">Springville / Salt Lake / I-15 public scales</a></li>
      <li><a href="/brigham-ogden/">Brigham / Ogden / I-15 public scales</a></li>
      <li><a href="/mccammon-idaho-falls/">McCammon / Idaho Falls / I-15 public scales</a></li>
      <li><a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84 public scales</a></li>
      <li><a href="/twin-falls-burley/">Twin Falls / Burley / I-84 public scales</a></li>
      <li><a href="/st-george-cedar-city/">St. George / Cedar City / I-15 public scales</a></li>
      <li><a href="/las-vegas/">Las Vegas / I-15 public scales</a></li>
      <li><a href="/i-15/">I-15 / High Desert public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(fn)


def springville_salt_lake_i15_body():
    order_cat = [
        "loves-springville-518",
        "flying-j-salt-lake-city-746",
        "loves-salt-lake-city-436",
        "flying-j-north-salt-lake-772",
        "ta-tooele-0060",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    ssl = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(ssl)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on the Wasatch Front tonight</h2>
    <p>Utah does not publish a CDFA-style public-scale grid we can cite for this corridor, and ScaleRegistry’s public-weighing page lists no walk-up house in Utah, Salt Lake, Davis, or Tooele County UT. We are not inventing one from industrial scale vendors, recyclers, landfill gate scales, or third-party trucker directories. Every stop below is a CAT Scale at a truck stop, verified on the operator’s own page.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Springville · Salt Lake City · North Salt Lake · Tooele · I-15 / I-80 · Utah, Salt Lake, Davis &amp; Tooele Counties UT · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in Springville / Salt Lake (I-15)</h1>
    <p class="lede">Five CAT Scales verified on the operators’ <em>own</em> location pages along the Wasatch Front north of Nephi: Love’s #518 Springville (I-15 Exit 260), Flying J #746 Salt Lake City (I-15 &amp; I-80 / SR-201 Exit 17), Love’s #436 Salt Lake City (I-80 Exit 118 / Redwood Rd), Flying J #772 North Salt Lake (I-215 Exit 27), and TA Tooele #0060 (I-80 Exit 99). Useful for U-Haul and PPM moves into the Provo / Salt Lake valley, RVs on I-15 / I-80, and horse trailers on the Wasatch Front. Heading southwest, the previous verified cluster is on <a href="/fillmore-nephi/">Fillmore / Nephi / I-15</a> (Nephi Exit 222). Heading northeast toward Idaho, see <a href="/brigham-ogden/">Brigham / Ogden / I-15</a> (Ogden Exit 343 / Brigham City Exit 363).</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Utah, Salt Lake, Davis &amp; Tooele Counties UT</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-15 / I-80 through Springville and Salt Lake</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Love’s #518 and #436 list CAT Scales among amenities; Flying J #746 and #772 list CAT Scale in amenities and answer yes to “has a CAT scale”; TA Tooele #0060 lists CAT Scale among amenities. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Utah weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Highway weigh / commercial-enforcement sites on I-15 and I-80 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Springville, Provo, Spanish Fork, Salt Lake City, North Salt Lake or Tooele County with an operator page that sells walk-up weighmaster certificates. Northern Utah I-15 CAT stops (Flying J #744 / ONE9 #294 Ogden and Love’s #686 Brigham City) now ship on <a href="/brigham-ogden/">Brigham / Ogden / I-15</a>. Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/ut/springville/loves-travel-stop-springville-518">Love’s #518 Springville</a> · <a href="https://locations.pilotflyingj.com/us/ut/salt-lake-city/2025-s-900-w">Flying J #746 Salt Lake City</a> · <a href="https://www.loves.com/locations/ut/salt-lake-city/loves-travel-stop-salt-lake-city-436">Love’s #436 Salt Lake City</a> · <a href="https://locations.pilotflyingj.com/us/ut/north-salt-lake/885-north-pointe-cir">Flying J #772 North Salt Lake</a> · <a href="https://www.ta-petro.com/location/ut/ta-tooele/">TA Tooele #0060</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/brigham-ogden/">Brigham / Ogden / I-15 public scales</a></li>
      <li><a href="/mccammon-idaho-falls/">McCammon / Idaho Falls / I-15 public scales</a></li>
      <li><a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84 public scales</a></li>
      <li><a href="/twin-falls-burley/">Twin Falls / Burley / I-84 public scales</a></li>
      <li><a href="/fillmore-nephi/">Fillmore / Nephi / I-15 public scales</a></li>
      <li><a href="/st-george-cedar-city/">St. George / Cedar City / I-15 public scales</a></li>
      <li><a href="/las-vegas/">Las Vegas / I-15 public scales</a></li>
      <li><a href="/i-15/">I-15 / High Desert public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(ssl)



def brigham_ogden_i15_body():
    order_cat = [
        "flying-j-ogden-744",
        "one9-ogden-294",
        "loves-brigham-city-686",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    bo = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(bo)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on northern Utah I-15 tonight</h2>
    <p>Utah does not publish a CDFA-style public-scale grid we can cite for this corridor, and ScaleRegistry’s public-weighing page lists no walk-up house in Weber or Box Elder County UT. We are not inventing one from industrial scale vendors, recyclers, landfill gate scales, or third-party trucker directories. Every stop below is a CAT Scale at a truck stop, verified on the operator’s own page.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Ogden · Brigham City · I-15 · Weber &amp; Box Elder Counties UT · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in Brigham / Ogden (I-15)</h1>
    <p class="lede">Three CAT Scales verified on the operators’ <em>own</em> location pages along I-15 north of the Salt Lake metro: Flying J #744 Ogden (I-15 Exit 343), ONE9 #294 Ogden (I-15 &amp; UT-39 Exit 344), and Love’s #686 Brigham City (I-15 Exit 363). Useful for U-Haul and PPM moves into Ogden / Brigham City, RVs headed toward Idaho on I-15, and horse trailers on the north Wasatch Front. Heading south, the previous verified cluster is on <a href="/springville-salt-lake/">Springville / Salt Lake / I-15</a> (North Salt Lake I-215 Exit 27). Heading north into Idaho, see <a href="/mccammon-idaho-falls/">McCammon / Idaho Falls / I-15</a> (McCammon Exit 47 / Idaho Falls Exit 113). Flying J #748 Willard and Flying J #774 Snowville answer yes to a CAT FAQ but still omit CAT Scale from their visible amenities lists — held back.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Weber &amp; Box Elder Counties UT</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-15 through Ogden and Brigham City</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Flying J #744 and ONE9 #294 list CAT Scale in amenities and answer yes to “has a CAT scale”; Love’s #686 lists CAT Scales among amenities. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Utah weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Highway weigh / commercial-enforcement sites on I-15 (including the Willard / Brigham weigh stations near Exit 358) are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Ogden, Brigham City, Tremonton or Weber/Box Elder County with an operator page that sells walk-up weighmaster certificates. Flying J #748 Willard (I-15 Exit 357) and Flying J #774 Snowville (I-84 Exit 7) still omit CAT Scale from their visible amenities lists despite FAQ-yes answers — held back (same pattern as Wells/Wendover). No Love’s own-page location found for Tremonton tonight. Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/ut/ogden/1172-west-21st-street">Flying J #744 Ogden</a> · <a href="https://locations.pilotflyingj.com/us/ut/ogden/1670-w-12th-st">ONE9 #294 Ogden</a> · <a href="https://www.loves.com/locations/ut/brigham-city/loves-travel-stop-brigham-city-686">Love’s #686 Brigham City</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/mccammon-idaho-falls/">McCammon / Idaho Falls / I-15 public scales</a></li>
      <li><a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84 public scales</a></li>
      <li><a href="/twin-falls-burley/">Twin Falls / Burley / I-84 public scales</a></li>
      <li><a href="/springville-salt-lake/">Springville / Salt Lake / I-15 public scales</a></li>
      <li><a href="/fillmore-nephi/">Fillmore / Nephi / I-15 public scales</a></li>
      <li><a href="/st-george-cedar-city/">St. George / Cedar City / I-15 public scales</a></li>
      <li><a href="/las-vegas/">Las Vegas / I-15 public scales</a></li>
      <li><a href="/i-15/">I-15 / High Desert public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(bo)


def mccammon_idaho_falls_i15_body():
    order_cat = [
        "flying-j-mccammon-641",
        "flying-j-idaho-falls-1043",
        "loves-idaho-falls-478",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    mif = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(mif)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on eastern Idaho I-15 tonight</h2>
    <p>Idaho does not publish a CDFA-style public-scale grid we can cite for this corridor, and ScaleRegistry’s public-weighing page lists no walk-up house in Bannock or Bonneville County ID. We are not inventing one from industrial scale vendors, grain elevators, recyclers, landfill gate scales, or third-party trucker directories. Every stop below is a CAT Scale at a truck stop, verified on the operator’s own page.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">McCammon · Pocatello · Idaho Falls · I-15 · Bannock &amp; Bonneville Counties ID · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in McCammon / Idaho Falls (I-15)</h1>
    <p class="lede">Three CAT Scales verified on the operators’ <em>own</em> location pages along I-15 in eastern Idaho: Flying J #641 McCammon (I-15 Exit 47, at US-30 south of Pocatello), and two at Idaho Falls I-15 Exit 113 — Flying J #1043 and Love’s #478. Useful for U-Haul and PPM moves into Pocatello or Idaho Falls, RVs headed to Yellowstone or Island Park, and horse trailers on the Snake River Plain. Heading south into Utah, the previous verified cluster is on <a href="/brigham-ogden/">Brigham / Ogden / I-15</a> (Brigham City Exit 363). TA Express Dubois #0940 (I-15 Exit 137) does not list a CAT Scale on its own page — not included.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Bannock &amp; Bonneville Counties ID</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-15 from McCammon to Idaho Falls</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Both Flying J pages list CAT Scale in amenities and answer yes to “has a CAT scale”; Love’s #478 lists CAT Scales in its own amenities. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Idaho weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Idaho port-of-entry and highway weigh / commercial-enforcement sites on I-15 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Pocatello, Blackfoot, Idaho Falls or Bannock/Bingham/Bonneville County with an operator page that sells walk-up weighmaster certificates. A Pocatello-proper or Blackfoot CAT stop on an operator’s own page (none found yet). Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/id/mccammon/587-e-us-30">Flying J #641 McCammon</a> · <a href="https://locations.pilotflyingj.com/us/id/idaho-falls/6485-w-overland-dr">Flying J #1043 Idaho Falls</a> · <a href="https://www.loves.com/locations/id/idaho-falls/loves-travel-stop-idaho-falls-478">Love’s #478 Idaho Falls</a> · <a href="https://www.ta-petro.com/location/id/ta-express-dubois/">TA Express Dubois #0940</a> (checked, no CAT listed) · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84 public scales</a></li>
      <li><a href="/twin-falls-burley/">Twin Falls / Burley / I-84 public scales</a></li>
      <li><a href="/brigham-ogden/">Brigham / Ogden / I-15 public scales</a></li>
      <li><a href="/springville-salt-lake/">Springville / Salt Lake / I-15 public scales</a></li>
      <li><a href="/fillmore-nephi/">Fillmore / Nephi / I-15 public scales</a></li>
      <li><a href="/elko-winnemucca/">Winnemucca / Elko / Wells / I-80 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
      <li><a href="/spokane-post-falls/">Spokane / Post Falls / I-90 public scales</a></li>
      <li><a href="/moses-lake-ritzville/">Moses Lake / Ritzville / I-90 public scales</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(mif)




def boise_treasure_valley_i84_body():
    order_cat = [
        "one9-1428-caldwell",
        "flying-j-caldwell-638",
        "ta-boise-0167",
        "pilot-350-mountain-home",
        "flying-j-jerome-640",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    btv = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(btv)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on Treasure Valley / I-84 tonight</h2>
    <p>Idaho does not publish a CDFA-style public-scale grid we can cite for this corridor, and ScaleRegistry’s public-weighing page lists no walk-up house in Ada, Canyon, Elmore or Jerome County ID. We are not inventing one from industrial scale vendors, grain elevators, recyclers, landfill gate scales, or third-party trucker directories. Every stop below is a CAT Scale at a truck stop, verified on the operator’s own page.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Boise · Caldwell · Mountain Home · Jerome · I-84 · Ada, Canyon, Elmore &amp; Jerome Counties ID · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in Boise / Treasure Valley (I-84)</h1>
    <p class="lede">Five CAT Scales verified on the operators’ <em>own</em> location pages along I-84 across southwestern Idaho, west to east: ONE9 #1428 Caldwell (I-84 business loop at W Simplot Blvd), Flying J #638 Caldwell (I-84 Exit 29), TA Boise #0167 (I-84 Exit 54), Pilot #350 Mountain Home (I-84/US-20 Exit 95), and Flying J #640 Jerome (I-84 Exit 173). Useful for U-Haul and PPM moves into Boise / Nampa / Caldwell, RVs on I-84 toward Twin Falls, and horse trailers on the Snake River Plain. Heading east on I-15 toward Pocatello / Idaho Falls, see <a href="/mccammon-idaho-falls/">McCammon / Idaho Falls / I-15</a>. ONE9 #777 Boise, ONE9 #1426 Nampa and ONE9 #1429 Fruitland still omit CAT Scale from their visible amenities lists (or have no amenities card) — held back. Heading east on I-84 past Jerome toward Burley, see <a href="/twin-falls-burley/">Twin Falls / Burley / I-84</a> (Love’s Bliss Exit 141, Love’s Heyburn Exit 211).</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Ada, Canyon, Elmore &amp; Jerome Counties ID</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-84 from Caldwell to Jerome</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. ONE9 #1428, Flying J #638, Pilot #350 and Flying J #640 list CAT Scale in amenities (Pilot #350 and both Flying Js also answer yes to “has a CAT scale”); TA Boise #0167 lists CAT Scale on TA Petro’s own page. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Idaho weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Idaho port-of-entry and highway weigh / commercial-enforcement sites on I-84 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Boise, Nampa, Caldwell, Mountain Home or Ada/Canyon/Elmore County with an operator page that sells walk-up weighmaster certificates. ONE9 #777 Boise, ONE9 #1426 Nampa and ONE9 #1429 Fruitland if their amenities cards start listing CAT Scale. A Love’s or other chain own-page CAT stop inside the Boise metro (Love’s Idaho stores are at Bliss, Heyburn, Idaho Falls and Post Falls). Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/id/caldwell/122-w-simplot-blvd">ONE9 #1428 Caldwell</a> · <a href="https://locations.pilotflyingj.com/us/id/caldwell/3512-franklin-rd">Flying J #638 Caldwell</a> · <a href="https://www.ta-petro.com/location/id/ta-boise/">TA Boise #0167</a> · <a href="https://locations.pilotflyingj.com/us/id/mountain-home/1050-us-20">Pilot #350 Mountain Home</a> · <a href="https://locations.pilotflyingj.com/us/id/jerome/5350-us-93">Flying J #640 Jerome</a> · <a href="https://locations.pilotflyingj.com/us/id/boise/3353-federal-way">ONE9 #777 Boise</a> (checked, amenities omit CAT) · <a href="https://locations.pilotflyingj.com/us/id/nampa/612-northside-blvd">ONE9 #1426 Nampa</a> (checked, no amenities card) · <a href="https://locations.pilotflyingj.com/us/id/fruitland/2001-hwy-30-w">ONE9 #1429 Fruitland</a> (checked, no amenities card) · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/twin-falls-burley/">Twin Falls / Burley / I-84 public scales</a></li>
      <li><a href="/ontario-baker-city/">Ontario / Baker City / I-84 (Oregon) public scales</a></li>
      <li><a href="/mccammon-idaho-falls/">McCammon / Idaho Falls / I-15 public scales</a></li>
      <li><a href="/brigham-ogden/">Brigham / Ogden / I-15 public scales</a></li>
      <li><a href="/elko-winnemucca/">Winnemucca / Elko / Wells / I-80 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
      <li><a href="/spokane-post-falls/">Spokane / Post Falls / I-90 public scales</a></li>
      <li><a href="/moses-lake-ritzville/">Moses Lake / Ritzville / I-90 public scales</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(btv)


def twin_falls_burley_i84_body():
    order_cat = [
        "loves-bliss-812",
        "flying-j-jerome-640",
        "loves-heyburn-334",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    tfb = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(tfb)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in the Magic Valley tonight</h2>
    <p>Idaho does not publish a CDFA-style public-scale grid we can cite for this corridor, and ScaleRegistry’s public-weighing page lists no walk-up house in Gooding, Jerome, Twin Falls, Cassia or Minidoka County ID. We are not inventing one from industrial scale vendors, grain elevators, dairy or feed scales, recyclers, landfill gate scales, or third-party trucker directories. Every stop below is a CAT Scale at a truck stop, verified on the operator’s own page.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Bliss · Jerome · Twin Falls · Burley · Heyburn · I-84 · Gooding, Jerome &amp; Minidoka Counties ID · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Twin Falls / Burley (I-84)</h1>
    <p class="lede">Three CAT Scales verified on the operators’ <em>own</em> location pages along I-84 through Idaho’s Magic Valley, west to east: Love’s #812 Bliss (I-84 Exit 141 / US-30), Flying J #640 Jerome (I-84 Exit 173, the US-93 interchange about 7 miles north of Twin Falls), and Love’s #334 Heyburn (I-84 Exit 211 / US-30, across the Snake from Burley). Useful for U-Haul and PPM moves into Twin Falls, Jerome, Burley or Rupert, RVs on I-84 between Boise and the Utah line, and horse trailers headed to the Hagerman Valley or the South Hills. Heading west toward Mountain Home and Boise, see <a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84</a>; heading east on I-86 / I-15 toward Pocatello, see <a href="/mccammon-idaho-falls/">McCammon / Idaho Falls / I-15</a>. There is no own-page-verified CAT stop inside Twin Falls city tonight.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Gooding, Jerome &amp; Minidoka Counties ID</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-84 from Bliss to Heyburn</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Both Love’s pages list CAT Scales in their amenities; Flying J #640 lists CAT Scale in amenities and answers yes to “has a CAT scale.” Flying J #640 also appears on the Boise / Treasure Valley page because it is the Twin Falls interchange. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Idaho weighmaster rules differ from California — confirm ticket needs with your TO or DMV equivalent. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Idaho port-of-entry and highway weigh / commercial-enforcement sites on I-84 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>A CAT or certified public scale inside Twin Falls city (US-93 / Kimberly Road) on an operator’s own page; third-party trucker directories list one, but we have not found the operator’s page. Other I-84 Magic Valley stops (Jerome Exit 165 / 168, Eden Exit 182) that third-party lists show with scales but that we have not verified on an operator page. Any dedicated public scale house in Twin Falls, Jerome, Cassia or Minidoka County with an operator page that sells walk-up weighmaster certificates. Livestock policy everywhere. Store-listed 24h vs published CAT staffing.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/id/bliss/loves-travel-stop-bliss-812">Love’s #812 Bliss</a> · <a href="https://locations.pilotflyingj.com/us/id/jerome/5350-us-93">Flying J #640 Jerome</a> · <a href="https://www.loves.com/locations/id/heyburn/loves-travel-stop-heyburn-334">Love’s #334 Heyburn</a> · <a href="https://www.loves.com/news/2020/december/loves-travel-stops-opens-four-new-locations-largest-location-ever-opens-in-idaho">Love’s newsroom: Bliss opening</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84 public scales</a></li>
      <li><a href="/mccammon-idaho-falls/">McCammon / Idaho Falls / I-15 public scales</a></li>
      <li><a href="/brigham-ogden/">Brigham / Ogden / I-15 public scales</a></li>
      <li><a href="/elko-winnemucca/">Winnemucca / Elko / Wells / I-80 public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
      <li><a href="/spokane-post-falls/">Spokane / Post Falls / I-90 public scales</a></li>
      <li><a href="/moses-lake-ritzville/">Moses Lake / Ritzville / I-90 public scales</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(tfb)


def spokane_post_falls_i90_body():
    order_cat = [
        "petro-spokane-0339",
        "broadway-flying-j-spokane-963",
        "broadway-flying-j-spokane-valley-967",
        "loves-post-falls-301",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    spk = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(spk)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Spokane / Coeur d’Alene tonight</h2>
    <p>We have not found a walk-up public scale house in Spokane or Kootenai County with an operator page we can cite, and ScaleRegistry’s public-weighing page lists none here. We are not inventing one from industrial scale vendors, grain elevators, recyclers, landfill or transfer-station gate scales, or third-party trucker directories. Every stop below is a CAT Scale at a truck stop, verified on the operator’s own page.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Spokane · Airway Heights · Spokane Valley · Post Falls · Coeur d’Alene · I-90 · Spokane County WA &amp; Kootenai County ID · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Spokane / Post Falls (I-90)</h1>
    <p class="lede">Four CAT Scales verified on the operators’ <em>own</em> location pages along I-90 from west Spokane to the Idaho line, west to east: Petro Spokane #0339 (I-90 Exit 272, Medical Lake Road), Broadway Flying J Spokane (I-90 Exit 276, Geiger Blvd; Pilot lists it as ONE9 Dealer #963), Broadway Flying J Spokane Valley (I-90 Exit 286, Broadway Ave; Pilot Dealer #967), and Love’s #301 Post Falls (I-90 Exit 2 in Idaho). Useful for U-Haul and PPM moves into Spokane, Spokane Valley, Liberty Lake, Post Falls or Coeur d’Alene, RVs on I-90, and horse trailers headed to the Palouse or the Idaho Panhandle. This is WeighHere’s first Washington page. For southern Idaho, see <a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Spokane County WA &amp; Kootenai County ID</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-90 from Spokane to Post Falls</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Petro Spokane lists CAT Scale on TA Petro’s own page; both Broadway Flying J plazas list CAT Scales on Broadway Group’s own pages (Pilot Company’s listing also shows CAT Scale for #967); Love’s #301 lists CAT Scales in its amenities. The two Broadway plazas post store hours that differ from Pilot’s “Open 24 Hours,” so call ahead late at night. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Washington and Idaho weighmaster rules differ from California — confirm ticket needs with your TO or licensing office. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Washington State Patrol and Idaho port-of-entry weigh stations on I-90 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Spokane, Spokane Valley or Coeur d’Alene with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all four stops (only store hours are published, and the two Broadway plazas’ own hours differ from Pilot’s listing). Other I-90 stops east of Post Falls toward Kellogg, or on US-395 north of Spokane, verified on an operator page. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.ta-petro.com/location/wa/petro-spokane/">Petro Spokane #0339</a> · <a href="https://broadwaygroup.com/locations/spokane-truck-stop/">Broadway Flying J Spokane (Exit 276)</a> · <a href="https://pilotcompany.com/locations/us/wa/spokane/3709-s-geiger-blvd">Pilot Company: ONE9 Dealer #963</a> · <a href="https://broadwaygroup.com/locations/spokane-valley-truck-stop/">Broadway Flying J Spokane Valley (Exit 286)</a> · <a href="https://pilotcompany.com/locations/us/wa/spokane/6606-e-broadway-ave">Pilot Company: Pilot Dealer #967</a> · <a href="https://www.loves.com/locations/id/post-falls/loves-travel-stop-post-falls-301">Love’s #301 Post Falls</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/moses-lake-ritzville/">Moses Lake / Ritzville / I-90 public scales</a></li>
      <li><a href="/pasco-prosser/">Pasco / Prosser / Tri-Cities public scales</a></li>
      <li><a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84 public scales</a></li>
      <li><a href="/twin-falls-burley/">Twin Falls / Burley / I-84 public scales</a></li>
      <li><a href="/mccammon-idaho-falls/">McCammon / Idaho Falls / I-15 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(spk)







def north_bend_ellensburg_i90_body():
    order_cat = [
        "ta-seattle-east-0176",
        "loves-ellensburg-413",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    nbe = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(nbe)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in North Bend / Ellensburg tonight</h2>
    <p>We have not found a walk-up public scale house in east King County or Kittitas County with an operator page we can cite, and ScaleRegistry’s public-weighing page lists none here. We are not inventing one from industrial scale vendors, gravel pits, hay and grain yards, recyclers, transfer-station gate scales, or third-party trucker directories. Both stops below are CAT Scales at truck stops, verified on TA Petro’s and Love’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">North Bend · Snoqualmie Pass · Cle Elum · Ellensburg · I-90 Cascades · King &amp; Kittitas Counties WA · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near North Bend &amp; Ellensburg, WA (I-90)</h1>
    <p class="lede">Two CAT Scales verified on the operators’ <em>own</em> location pages on I-90 across the Cascades, west to east: TA Seattle East #0176 in North Bend (I-90 Exit 34) and Love’s #413 Ellensburg (I-90 Exit 106 at US-97). They sit on opposite sides of Snoqualmie Pass, about 72 interstate miles apart. Useful for U-Haul and PPM moves out of the Seattle eastside, Issaquah or Snoqualmie, RVs and fifth-wheels heading over the pass, and horse trailers bound for the Kittitas Valley. For the rest of I-90 east, see <a href="/moses-lake-ritzville/">Moses Lake / Ritzville</a> and <a href="/spokane-post-falls/">Spokane / Post Falls</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · King &amp; Kittitas Counties WA</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-90 from North Bend to Ellensburg</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. TA Seattle East lists CAT Scale on TA Petro’s own page but publishes no 24-hour or scale hours, so call before you go. Love’s #413 lists CAT Scales in its amenities and lists the store as Open 24-hours; that is store hours, not a published CAT-staffing schedule. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. If you are weighing to decide whether a heavy trailer should cross Snoqualmie Pass, weigh at North Bend before the climb. Washington weighmaster rules differ from California — confirm ticket needs with your TO or licensing office. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Washington State Patrol weigh stations on I-90 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in North Bend, Issaquah, Cle Elum or Ellensburg with an operator page that sells walk-up weighmaster certificates. TA Seattle East’s hours (the page lists restaurant and truck-service hours only) and CAT-scale staffing hours at both stops. Pilot / Flying J own-page CAT stops closer to Seattle have not been checked yet. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.ta-petro.com/location/wa/ta-seattle-east/">TA Seattle East #0176</a> · <a href="https://www.loves.com/locations/wa/ellensburg/loves-travel-stop-ellensburg-413">Love’s #413 Ellensburg</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/moses-lake-ritzville/">Moses Lake / Ritzville / I-90 public scales</a></li>
      <li><a href="/spokane-post-falls/">Spokane / Post Falls / I-90 public scales</a></li>
      <li><a href="/pasco-prosser/">Pasco / Prosser / Tri-Cities public scales</a></li>
      <li><a href="/portland-troutdale/">Portland / Troutdale / Aurora public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(nbe)


def moses_lake_ritzville_i90_body():
    order_cat = [
        "loves-moses-lake-827",
        "loves-ritzville-514",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    mlr = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(mlr)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Moses Lake / Ritzville tonight</h2>
    <p>We have not found a walk-up public scale house in Grant or Adams County with an operator page we can cite, and ScaleRegistry’s public-weighing page lists none here. We are not inventing one from industrial scale vendors, grain elevators, recyclers, landfill or transfer-station gate scales, or third-party trucker directories. Every stop below is a CAT Scale at a Love’s Travel Stop, verified on Love’s own location page.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Moses Lake · Ritzville · I-90 mid-Washington · Grant &amp; Adams Counties · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Moses Lake / Ritzville (I-90)</h1>
    <p class="lede">Two CAT Scales verified on Love’s <em>own</em> location pages on mid-Washington I-90, west to east: Love’s #827 Moses Lake (I-90 Exit 174) and Love’s #514 Ritzville (I-90 Exit 221). About 47 miles apart on the corridor between Seattle and Spokane. Useful for U-Haul and PPM moves into Moses Lake, Ephrata, Othello or Ritzville, RVs crossing central Washington on I-90, and horse trailers headed to the Columbia Basin. For the Spokane end of I-90, see <a href="/spokane-post-falls/">Spokane / Post Falls / I-90</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Grant &amp; Adams Counties WA</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-90 from Moses Lake to Ritzville</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Both Love’s #827 and Love’s #514 list CAT Scales in their amenities and list the store as Open 24-hours — that is store hours, not a published CAT-staffing schedule. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Washington weighmaster rules differ from California — confirm ticket needs with your TO or licensing office. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Washington State Patrol weigh stations on I-90 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Moses Lake, Ephrata, Othello or Ritzville with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at both Love’s stops (only store hours are published). For the next CAT stops west toward Seattle, see <a href="/north-bend-ellensburg/">North Bend / Ellensburg / I-90</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/wa/moses-lake/loves-travel-stop-moses-lake-827">Love’s #827 Moses Lake</a> · <a href="https://www.loves.com/locations/wa/ritzville/loves-travel-stop-ritzville-514">Love’s #514 Ritzville</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/north-bend-ellensburg/">North Bend / Ellensburg / I-90 public scales</a></li>
      <li><a href="/spokane-post-falls/">Spokane / Post Falls / I-90 public scales</a></li>
      <li><a href="/pasco-prosser/">Pasco / Prosser / Tri-Cities public scales</a></li>
      <li><a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84 public scales</a></li>
      <li><a href="/twin-falls-burley/">Twin Falls / Burley / I-84 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(mlr)



def pasco_prosser_tri_cities_body():
    order_cat = [
        "loves-pasco-811",
        "loves-prosser-681",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    tcp = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(tcp)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in the Tri-Cities tonight</h2>
    <p>We have not found a walk-up public scale house in Franklin or Benton County with an operator page we can cite, and ScaleRegistry’s public-weighing page lists none here. We are not inventing one from industrial scale vendors, grain elevators, recyclers, landfill or transfer-station gate scales, or third-party trucker directories. Both stops below are CAT Scales at Love’s Travel Stops, verified on Love’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Pasco · Kennewick · Richland · Prosser · US-395 &amp; I-82 · Franklin &amp; Benton Counties · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Pasco / Prosser (Tri-Cities, WA)</h1>
    <p class="lede">Two CAT Scales verified on Love’s <em>own</em> location pages in the Tri-Cities area of south-central Washington: Love’s #811 Pasco (US-395 at the Kartchner St exit) and Love’s #681 Prosser (I-82 Exit 80 at Gap Rd), about 34 miles apart as the crow flies. Useful for U-Haul and PPM moves into Pasco, Kennewick, Richland or the Yakima Valley, RVs on I-82 between Yakima and the Oregon line, and horse trailers headed to the Columbia Basin. For I-90, see <a href="/moses-lake-ritzville/">Moses Lake / Ritzville</a> and <a href="/spokane-post-falls/">Spokane / Post Falls</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Franklin &amp; Benton Counties WA</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales in Pasco and Prosser</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Both Love’s #811 and Love’s #681 list CAT Scales in their amenities and list the store as open 24 hours — that is store hours, not a published CAT-staffing schedule. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Washington weighmaster rules differ from California — confirm ticket needs with your TO or licensing office. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Washington State Patrol weigh stations on I-82 and US-395 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Pasco, Kennewick, Richland, Benton City or Prosser with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at both Love’s stops (only store hours are published). TA Grandview (I-82 Exit 73) does not list a CAT Scale on TA’s own page, so it is not listed. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/wa/pasco/loves-travel-stop-pasco-811">Love’s #811 Pasco</a> · <a href="https://www.loves.com/locations/wa/prosser/loves-travel-stop-prosser-681">Love’s #681 Prosser</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/moses-lake-ritzville/">Moses Lake / Ritzville / I-90 public scales</a></li>
      <li><a href="/spokane-post-falls/">Spokane / Post Falls / I-90 public scales</a></li>
      <li><a href="/portland-troutdale/">Portland / Troutdale / Aurora public scales</a></li>
      <li><a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(tcp)


def portland_troutdale_aurora_body():
    order_cat = [
        "ta-troutdale-0183",
        "loves-troutdale-449",
        "ta-aurora-0056",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    pdx = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(pdx)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in the Portland metro tonight</h2>
    <p>We have not found a walk-up public scale house in Multnomah, Clackamas, Washington or Marion County with an operator page we can cite, and ScaleRegistry’s public-weighing page lists none in Oregon. We are not inventing one from industrial scale vendors, gravel yards, recyclers, transfer-station gate scales, or third-party trucker directories. All three stops below are CAT Scales at truck stops, verified on TA Petro’s and Love’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Portland · Gresham · Troutdale · Wilsonville · Aurora · I-84 &amp; I-5 · Multnomah &amp; Marion Counties OR · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Portland, OR (Troutdale &amp; Aurora)</h1>
    <p class="lede">Three CAT Scales verified on the operators’ <em>own</em> location pages around the Portland metro: TA Troutdale #0183 and Love’s #449 Troutdale, both at I-84 Exit 17 on the east edge of town, and TA Aurora #0056 at I-5 Exit 278 south of Wilsonville. Troutdale and Aurora are about 29 miles apart as the crow flies. Useful for U-Haul and PPM moves into Portland, Gresham, Beaverton, Vancouver WA or the north Willamette Valley, RVs heading up the Columbia River Gorge on I-84, and horse trailers on I-5. This is WeighHere’s first Oregon page. For Washington, see <a href="/pasco-prosser/">Pasco / Prosser / Tri-Cities</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Multnomah &amp; Marion Counties OR</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales in Troutdale and Aurora</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. TA Troutdale and TA Aurora list CAT Scale on TA Petro’s own pages and show the location as Open 24 Hours; Love’s #449 lists CAT Scales in its amenities and lists the store as Open 24-hours. Those are store hours, not a published CAT-staffing schedule. If one Troutdale scale is busy, the other is at the same exit. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Oregon weighmaster rules differ from California — confirm ticket needs with your TO or licensing office. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Oregon DOT weigh stations on I-5 and I-84 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Portland, Gresham, Beaverton, Hillsboro, Oregon City or Woodburn with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all three stops (only store hours are published). Pilot / Flying J own-page CAT stops in the metro have not been checked yet. For the next CAT stops south on I-5, see <a href="/eugene-albany-roseburg/">Albany / Eugene / Roseburg / I-5</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.ta-petro.com/location/or/ta-troutdale/">TA Troutdale #0183</a> · <a href="https://www.loves.com/locations/or/troutdale/loves-travel-stop-troutdale-449">Love’s #449 Troutdale</a> · <a href="https://www.ta-petro.com/location/or/ta-aurora/">TA Aurora #0056</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/biggs-boardman-stanfield/">Biggs / Boardman / Stanfield / I-84 public scales</a></li>
      <li><a href="/eugene-albany-roseburg/">Albany / Eugene / Roseburg / I-5 public scales</a></li>
      <li><a href="/pasco-prosser/">Pasco / Prosser / Tri-Cities public scales</a></li>
      <li><a href="/moses-lake-ritzville/">Moses Lake / Ritzville / I-90 public scales</a></li>
      <li><a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84 public scales</a></li>
      <li><a href="/weed-yreka/">Weed / Yreka / I-5 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(pdx)



def eugene_albany_roseburg_i5_body():
    order_cat = [
        "loves-albany-728",
        "ta-coburg-0482",
        "loves-roseburg-312",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    ear = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(ear)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in the Willamette Valley or Douglas County tonight</h2>
    <p>We have not found a walk-up public scale house in Linn, Benton, Lane or Douglas County with an operator page we can cite, and ScaleRegistry’s public-weighing page lists none in Oregon. We are not inventing one from industrial scale vendors, gravel yards, mills, recyclers, transfer-station gate scales, or third-party trucker directories. All three stops below are CAT Scales at truck stops, verified on Love’s and TA Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Albany · Corvallis · Eugene · Springfield · Coburg · Roseburg · I-5 · Linn, Lane &amp; Douglas Counties OR · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-5 near Eugene, OR (Albany, Coburg &amp; Roseburg)</h1>
    <p class="lede">Three CAT Scales verified on the operators’ <em>own</em> location pages along I-5 through the southern Willamette Valley: Love’s #728 Albany at Exit 238, TA Coburg #0482 at Exit 199 just north of Eugene, and Love’s #312 Roseburg at Exit 119. Albany to Coburg is about 39 interstate miles; Coburg to Roseburg is about 80. Useful for U-Haul and PPM moves into Eugene, Springfield, Corvallis, Albany or Roseburg, RVs heading down I-5 toward southern Oregon and California, and horse trailers in the valley. For the Portland metro, see <a href="/portland-troutdale/">Portland / Troutdale / Aurora</a>; south of the state line, see <a href="/weed-yreka/">Weed / Yreka / I-5</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Linn, Lane &amp; Douglas Counties OR</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales in Albany, Coburg and Roseburg</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Love’s #728 Albany and Love’s #312 Roseburg list CAT Scales in their amenities and list the store and Truck Care as Open 24-hours; TA Coburg lists CAT Scale on TA Petro’s own page and shows the location as Open 24 Hours. Those are store hours, not a published CAT-staffing schedule. None of the stops we have verified is inside Eugene itself — Coburg (Exit 199) is the closest. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Oregon weighmaster rules differ from California — confirm ticket needs with your TO or licensing office. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Oregon DOT weigh stations on I-5 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Albany, Corvallis, Eugene, Springfield or Roseburg with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all three stops (only store hours are published). Pilot / Flying J own-page CAT stops in the valley have not been checked yet. South of Roseburg, Petro Phoenix #0324 (I-5 Exit 24, near Medford) lists CAT Scale on TA Petro’s page but is held until it has a nearby partner stop. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/or/albany/loves-travel-stop-albany-728">Love’s #728 Albany</a> · <a href="https://www.ta-petro.com/location/or/ta-coburg/">TA Coburg #0482</a> · <a href="https://www.loves.com/locations/or/roseburg/loves-travel-stop-roseburg-312">Love’s #312 Roseburg</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/madras-klamath-falls/">Madras / Klamath Falls / US-97 public scales</a></li>
      <li><a href="/medford-central-point/">Medford / Central Point / Phoenix / I-5 public scales</a></li>
      <li><a href="/portland-troutdale/">Portland / Troutdale / Aurora public scales</a></li>
      <li><a href="/weed-yreka/">Weed / Yreka / I-5 public scales</a></li>
      <li><a href="/pasco-prosser/">Pasco / Prosser / Tri-Cities public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(ear)


def ontario_baker_city_i84_body():
    order_cat = [
        "loves-ontario-372",
        "loves-baker-city-569",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    obc = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(obc)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Malheur or Baker County tonight</h2>
    <p>We have not found a walk-up public scale house in Ontario, Vale, Nyssa, Huntington or Baker City with an operator page we can cite, and ScaleRegistry’s public-weighing page lists none in Oregon. We are not inventing one from grain elevators, feedlots, gravel yards, transfer-station gate scales, or third-party trucker directories. Both stops below are CAT Scales at Love’s truck stops, verified on Love’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Ontario · Payette · Fruitland · Huntington · Baker City · I-84 · Malheur &amp; Baker Counties OR · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-84 in eastern Oregon (Ontario &amp; Baker City)</h1>
    <p class="lede">Two CAT Scales verified on Love’s <em>own</em> location pages along I-84 in eastern Oregon: Love’s #372 Ontario at Exit 374, right at the Idaho line, and Love’s #569 Baker City at Exit 304. They are about 70 interstate miles apart. Useful for U-Haul and PPM moves between the Treasure Valley and Oregon, RVs and fifth-wheels heading over the Blue Mountains, and horse trailers out of ranch country. Heads up: Ontario keeps Mountain Time like Boise, while Baker City is on Pacific Time. For the Idaho side, see <a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84</a>; farther west, see <a href="/portland-troutdale/">Portland / Troutdale / Aurora</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Malheur &amp; Baker Counties OR</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales in Ontario and Baker City</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Love’s #372 Ontario lists CAT Scales in its amenities and lists the store as Open 24-hours (Truck Care 6 a.m.–11 p.m.); Love’s #569 Baker City lists CAT Scales and lists both the store and Truck Care as Open 24-Hours. Those are store hours, not a published CAT-staffing schedule. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Oregon weighmaster rules differ from California — confirm ticket needs with your TO or licensing office. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Oregon DOT weigh stations and ports of entry on I-84 (including the Ontario-area port near the Idaho line) are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Ontario, Vale, Nyssa or Baker City with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at both stops (only store hours are published). Pilot / Flying J own-page CAT stops in eastern Oregon have not been checked yet, and TA Huntington (I-84 Exit 345) did not list a CAT Scale on TA Petro’s page at our last check. La Grande, Pendleton and Boardman (Love’s #650, Exit 159) are the next stops west and are not on this page. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/or/ontario/loves-travel-stop-ontario-372">Love’s #372 Ontario</a> · <a href="https://www.loves.com/locations/or/baker-city/loves-travel-stop-baker-city-569">Love’s #569 Baker City</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/biggs-boardman-stanfield/">Biggs / Boardman / Stanfield / I-84 public scales</a></li>
      <li><a href="/madras-klamath-falls/">Madras / Klamath Falls / US-97 public scales</a></li>
      <li><a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84 public scales</a></li>
      <li><a href="/twin-falls-burley/">Twin Falls / Burley / I-84 public scales</a></li>
      <li><a href="/pasco-prosser/">Pasco / Prosser / Tri-Cities public scales</a></li>
      <li><a href="/portland-troutdale/">Portland / Troutdale / Aurora public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(obc)


def madras_klamath_falls_us97_body():
    order_cat = [
        "loves-madras-795",
        "loves-klamath-falls-823",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    mkf = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(mkf)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Jefferson, Deschutes or Klamath County tonight</h2>
    <p>We have not found a walk-up public scale house in Madras, Redmond, Bend, La Pine, Chiloquin or Klamath Falls with an operator page we can cite, and ScaleRegistry’s public-weighing page lists none in Oregon. We are not inventing one from grain elevators, mills, gravel yards, transfer-station gate scales, or third-party trucker directories. Both stops below are CAT Scales at Love’s truck stops, verified on Love’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Madras · Redmond · Bend · Chiloquin · Klamath Falls · US-97 · Jefferson &amp; Klamath Counties OR · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on US-97 in central Oregon (Madras &amp; Klamath Falls)</h1>
    <p class="lede">Two CAT Scales verified on Love’s <em>own</em> location pages along US-97, central Oregon’s north–south highway: Love’s #795 Madras at the Hall Rd exit on US-97 / US-26, north of Redmond and Bend, and Love’s #823 Klamath Falls at the Dan O’Brien Way exit, near the California end of the corridor. Useful for U-Haul and PPM moves into Bend and Redmond, RVs and fifth-wheels headed for the high desert and Crater Lake country, and horse and stock trailers out of ranch country. We have not verified a CAT Scale in Bend or Redmond itself. For I-5, see <a href="/eugene-albany-roseburg/">Albany / Eugene / Roseburg / I-5</a>; south into California, see <a href="/weed-yreka/">Weed / Yreka / I-5</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Jefferson &amp; Klamath Counties OR</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales in Madras and Klamath Falls</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Love’s #795 Madras and Love’s #823 Klamath Falls both list CAT Scales in their amenities and list the store as Open 24-Hours. Those are store hours, not a published CAT-staffing schedule. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Oregon weighmaster rules differ from California — confirm ticket needs with your TO or licensing office. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Oregon DOT weigh stations on US-97 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Madras, Redmond, Bend or Klamath Falls with an operator page that sells walk-up weighmaster certificates. A CAT Scale in Bend or Redmond (none verified on an operator page yet). CAT-scale staffing hours at both stops (only store hours are published). Pilot / Flying J and TA Petro own-page CAT stops on US-97 have not been checked. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/or/madras/loves-travel-stop-madras-795">Love’s #795 Madras</a> · <a href="https://www.loves.com/locations/or/klamath-falls/loves-travel-stop-klamath-falls-823">Love’s #823 Klamath Falls</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/biggs-boardman-stanfield/">Biggs / Boardman / Stanfield / I-84 public scales</a></li>
      <li><a href="/eugene-albany-roseburg/">Albany / Eugene / Roseburg / I-5 public scales</a></li>
      <li><a href="/medford-central-point/">Medford / Central Point / Phoenix / I-5 public scales</a></li>
      <li><a href="/portland-troutdale/">Portland / Troutdale / Aurora public scales</a></li>
      <li><a href="/ontario-baker-city/">Ontario / Baker City / I-84 public scales</a></li>
      <li><a href="/weed-yreka/">Weed / Yreka / I-5 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(mkf)


def biggs_boardman_stanfield_i84_body():
    order_cat = [
        "pilot-biggs-195",
        "loves-boardman-650",
        "pilot-stanfield-390",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    bbs = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(bbs)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Sherman, Morrow or Umatilla County tonight</h2>
    <p>We have not found a walk-up public scale house in Biggs, Arlington, Boardman, Hermiston, Stanfield or Pendleton with an operator page we can cite, and ScaleRegistry’s public-weighing page lists none in Oregon. We are not inventing one from grain elevators, potato sheds, feedlots, landfill gate scales, or third-party trucker directories. All three stops below are CAT Scales at truck stops, verified on Pilot’s and Love’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Biggs Junction · Arlington · Boardman · Hermiston · Stanfield · Pendleton · I-84 Columbia River Gorge &amp; Basin · Sherman, Morrow &amp; Umatilla Counties OR · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-84 along the Columbia River (Biggs, Boardman &amp; Stanfield)</h1>
    <p class="lede">Three CAT Scales verified on the operators’ <em>own</em> location pages along I-84 east of The Dalles: Pilot #195 at Biggs Junction (Exit 104, where US-97 crosses the river), Love’s #650 Boardman (Exit 159), and Pilot #390 Stanfield (Exit 188, at US-395 between Hermiston and Pendleton). Useful for U-Haul and PPM moves into the Hermiston–Tri-Cities area, RVs and fifth-wheels running the Gorge, and horse and stock trailers out of wheat and ranch country. Pilot says Stanfield has store work underway, so call before you drive there. East over the Blue Mountains, see <a href="/ontario-baker-city/">Ontario / Baker City / I-84</a>; west, see <a href="/portland-troutdale/">Portland / Troutdale</a>; north across the river, see <a href="/pasco-prosser/">Pasco / Prosser / Tri-Cities</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Sherman, Morrow &amp; Umatilla Counties OR</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales at Biggs, Boardman and Stanfield</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Pilot #195 Biggs and Pilot #390 Stanfield list CAT Scale among their store offerings and say Open 24 Hours; Love’s #650 Boardman lists CAT Scales and a store open 24 hours. Those are store hours, not a published CAT-staffing schedule. Pilot posts a “store enhancements underway — some amenities temporarily unavailable” notice on the Stanfield page, so confirm the scale is in service first. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Oregon weighmaster rules differ from California — confirm ticket needs with your TO or licensing office. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Oregon DOT weigh stations and ports of entry on I-84 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Boardman, Hermiston, Pendleton or The Dalles with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all three stops (only store hours are published). Whether Stanfield’s scale is affected by the store work Pilot mentions. Flying J #934 La Grande (Exit 265) does not list CAT Scale in its own offerings tonight, so it is not on this page. No Pendleton or Hermiston CAT has been verified on an operator page. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/or/wasco/91485-biggs-rufus-hwy">Pilot #195 Biggs Junction</a> · <a href="https://www.loves.com/locations/or/boardman/loves-travel-stop-boardman-650">Love’s #650 Boardman</a> · <a href="https://locations.pilotflyingj.com/us/or/stanfield/2115-s-hwy-395">Pilot #390 Stanfield</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/ontario-baker-city/">Ontario / Baker City / I-84 public scales</a></li>
      <li><a href="/pasco-prosser/">Pasco / Prosser / Tri-Cities public scales</a></li>
      <li><a href="/madras-klamath-falls/">Madras / Klamath Falls / US-97 public scales</a></li>
      <li><a href="/portland-troutdale/">Portland / Troutdale / Aurora public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(bbs)


def medford_central_point_i5_body():
    order_cat = [
        "pilot-central-point-391",
        "petro-phoenix-0324",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    mcp = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(mcp)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Jackson County tonight</h2>
    <p>We have not found a walk-up public scale house in Medford, Central Point, Phoenix, Ashland or White City with an operator page we can cite, and ScaleRegistry’s public-weighing page lists none in Oregon. We are not inventing one from lumber mills, rock quarries, landfill gate scales, or third-party trucker directories. Both stops below are CAT Scales at truck stops, verified on Pilot’s and TA Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Medford · Central Point · Phoenix · Ashland · Rogue Valley · I-5 · Jackson County OR · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in Medford and the Rogue Valley (Central Point &amp; Phoenix, I-5)</h1>
    <p class="lede">Two CAT Scales verified on the operators’ <em>own</em> location pages, nine miles apart on I-5 through the Rogue Valley: Pilot #391 Central Point (Exit 33, north side of Medford) and Petro Phoenix #0324 (Exit 24 at Fern Valley Rd, south side of Medford). Useful for U-Haul and PPM moves into southern Oregon, RVs and fifth-wheels before or after the Siskiyou Summit, and horse and stock trailers out of the valley. South over the pass, see <a href="/weed-yreka/">Weed / Yreka / I-5</a>; north, see <a href="/eugene-albany-roseburg/">Albany / Eugene / Roseburg</a>; east on OR-140, see <a href="/madras-klamath-falls/">Madras / Klamath Falls / US-97</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Jackson County OR</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales at Central Point and Phoenix</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Pilot #391 lists CAT Scale among its store offerings and says Open 24 Hours; Petro Phoenix lists CAT Scale among its amenities and says Open 24 Hours. Those are store hours, not a published CAT-staffing schedule. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. Oregon weighmaster rules differ from California — confirm ticket needs with your TO or licensing office. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Oregon DOT weigh stations and ports of entry on I-5 (including the Ashland port near the California line) are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Medford, White City or Grants Pass with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at both stops (only store hours are published). No Grants Pass or Ashland CAT has been verified on an operator page. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/or/central-point/1600-e-pine-st">Pilot #391 Central Point</a> · <a href="https://www.ta-petro.com/location/or/petro-phoenix/">Petro Phoenix #0324</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/weed-yreka/">Weed / Yreka / I-5 public scales</a></li>
      <li><a href="/eugene-albany-roseburg/">Albany / Eugene / Roseburg / I-5 public scales</a></li>
      <li><a href="/madras-klamath-falls/">Madras / Klamath Falls / US-97 public scales</a></li>
      <li><a href="/corning-orland/">Corning / Orland / I-5 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(mcp)


def gallup_milan_i40_body():
    order_cat = [
        "ta-gallup-0008",
        "flying-j-305-jamestown",
        "petro-milan-0313",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    gml = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(gml)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this stretch of I-40</h2>
    <p>We have not found a walk-up public scale house in Gallup, Thoreau, Grants or Milan with an operator page we can cite, and ScaleRegistry’s public-weighing page lists none in New Mexico. We are not inventing one from mines, quarries, landfill gate scales, or third-party trucker directories. All three stops below are CAT Scales at truck stops, verified on TA Petro’s and Pilot Flying J’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Gallup · Jamestown · Grants · Milan · I-40 · McKinley &amp; Cibola Counties NM · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in Gallup and western New Mexico (Jamestown &amp; Milan, I-40)</h1>
    <p class="lede">Three CAT Scales verified on the operators’ <em>own</em> location pages along I-40 in western New Mexico: TA Gallup #0008 (Exit 16), Flying J #305 Jamestown (Exit 39) and Petro Milan #0313 (Exit 79, next to Grants). Useful for U-Haul and PPM moves crossing from Arizona, RVs and fifth-wheels on the old Route 66 corridor, and horse and stock trailers heading toward Albuquerque. West into Arizona, see <a href="/flagstaff-winslow/">Flagstaff / Winslow / Holbrook / I-40</a> and <a href="/kingman/">Kingman / I-40</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · McKinley &amp; Cibola Counties NM</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales at Gallup, Jamestown and Milan</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Flying J #305 includes CAT Scale in its store offerings and says Open 24 Hours. TA Gallup and Petro Milan list CAT Scale among their amenities and say fuel is available 24/7, but the hours they print are restaurant hours, so we leave their scale hours blank. None of the three publishes a CAT-staffing schedule. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. New Mexico weighmaster rules differ from California — confirm ticket needs with your TO or licensing office. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>New Mexico ports of entry on I-40 (including the Gallup port near the Arizona line) are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Gallup or Grants with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all three stops. ONE9 #1358 Gallup (Exit 16) is held: its page FAQ has said it has a CAT scale, but its own offerings list does not include one. Love’s #215 Gallup does not list a CAT Scale on its own page. Albuquerque CAT stops now live on <a href="/albuquerque/">Albuquerque / I-40 · I-25</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.ta-petro.com/location/nm/ta-gallup/">TA Gallup #0008</a> · <a href="https://locations.pilotflyingj.com/us/nm/jamestown/1-giant-crossing">Flying J #305 Jamestown</a> · <a href="https://www.ta-petro.com/location/nm/petro-milan/">Petro Milan #0313</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/albuquerque/">Albuquerque / I-40 · I-25 public scales</a></li>
      <li><a href="/flagstaff-winslow/">Flagstaff / Winslow / I-40 public scales</a></li>
      <li><a href="/kingman/">Kingman / I-40 public scales</a></li>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(gml)


def albuquerque_body():
    order_cat = [
        "flying-j-689-albuquerque",
        "ta-albuquerque-0081",
        "pilot-1106-albuquerque",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    abq = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(abq)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Albuquerque yet</h2>
    <p>We have not found a walk-up public scale house in Albuquerque with an operator page we can cite, and ScaleRegistry’s public-weighing page lists none in New Mexico. We are not inventing one from gravel yards, recyclers, landfill gate scales, or third-party trucker directories. All three stops below are CAT Scales at truck stops, verified on TA Petro’s and Pilot Flying J’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Albuquerque · I-40 · I-25 · Bernalillo County NM · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in Albuquerque, New Mexico (I-40 and I-25)</h1>
    <p class="lede">Three CAT Scales verified on the operators’ <em>own</em> location pages in Albuquerque: Flying J #689 on the west side (I-40 Exit 153), TA Albuquerque #0081 at the Big I (I-40 Exit 159A/D, I-25 Exit 225/227) and Pilot #1106 on Broadway at the south edge of town (I-25 Exit 215). Useful for U-Haul and PPM moves through New Mexico, RVs and fifth-wheels on I-40 or I-25, and horse and stock trailers heading for the Rio Grande Valley. West on I-40, see <a href="/gallup-milan/">Gallup / Jamestown / Milan / I-40</a>; east, see <a href="/moriarty-santa-rosa/">Moriarty / Santa Rosa / I-40</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Bernalillo County NM</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales in Albuquerque</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Flying J #689 and Pilot #1106 include CAT Scale in their store offerings and say Open 24 Hours. TA Albuquerque lists CAT Scale among its amenities and says fuel is available 24/7, but publishes no 24-hour store statement, so we leave its scale hours blank. None of the three publishes a CAT-staffing schedule. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. New Mexico weighmaster rules differ from California — confirm ticket needs with your TO or licensing office. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>New Mexico ports of entry on I-40 and I-25 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Albuquerque with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all three stops. East on I-40, Pilot #475 Moriarty, TA Moriarty and TA Santa Rosa now live on <a href="/moriarty-santa-rosa/">Moriarty / Santa Rosa / I-40</a>. South on I-25 to I-10, Las Cruces, Deming and Lordsburg stops now live on <a href="/las-cruces-deming-lordsburg/">Las Cruces / Deming / Lordsburg / I-10</a>. South on I-25, Love’s #726 Belen and Love’s #1045 Truth or Consequences are on <a href="/belen-truth-or-consequences/">Belen / Truth or Consequences / I-25</a>. Los Lunas, Socorro and Santa Fe stops are unchecked. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/nm/albuquerque/9911-avalon-rd-nw">Flying J #689 Albuquerque</a> · <a href="https://www.ta-petro.com/location/nm/ta-albuquerque/">TA Albuquerque #0081</a> · <a href="https://locations.pilotflyingj.com/us/nm/albuquerque/9220-broadway-blvd-se">Pilot #1106 Albuquerque</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/moriarty-santa-rosa/">Moriarty / Santa Rosa / I-40 public scales</a></li>
      <li><a href="/tucumcari-glenrio/">Tucumcari / Glenrio / I-40 public scales</a></li>
      <li><a href="/belen-truth-or-consequences/">Belen / Truth or Consequences / I-25 public scales</a></li>
      <li><a href="/gallup-milan/">Gallup / Jamestown / Milan / I-40 public scales</a></li>
      <li><a href="/flagstaff-winslow/">Flagstaff / Winslow / I-40 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(abq)


def las_cruces_deming_lordsburg_body():
    order_cat = [
        "loves-259-las-cruces",
        "pilot-266-las-cruces",
        "ta-las-cruces-0014",
        "petro-deming-0385",
        "pilot-163-lordsburg",
        "flying-j-690-lordsburg",
        "loves-276-lordsburg",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    lcdl = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(lcdl)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on I-10 in southern New Mexico yet</h2>
    <p>We have not found a walk-up public scale house in Las Cruces, Deming or Lordsburg with an operator page we can cite, and ScaleRegistry’s public-weighing page lists none in New Mexico. We are not inventing one from gravel yards, feed lots, pecan or chile processors, landfill gate scales, or third-party trucker directories. All seven stops below are CAT Scales at truck stops, verified on Love’s, Pilot Flying J’s and TA Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Las Cruces · Deming · Lordsburg · I-10 · Doña Ana, Luna &amp; Hidalgo Counties NM · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-10 in southern New Mexico (Las Cruces, Deming &amp; Lordsburg)</h1>
    <p class="lede">Seven CAT Scales verified on the operators’ <em>own</em> location pages on I-10 between El Paso and the Arizona line: Love’s #259 (Exit 132), Pilot #266 and TA Las Cruces #0014 (both Exit 139) in Las Cruces, Petro Deming #0385 (Exit 68), and Pilot #163, Flying J #690 (both Exit 24) and Love’s #276 (Exit 20) in Lordsburg. Useful for U-Haul and PPM moves to or from Fort Bliss, White Sands and Holloman, RVs and snowbird fifth-wheels on I-10, and horse and stock trailers crossing the bootheel. West into Arizona, see <a href="/tucson-benson/">Tucson / Benson / I-10</a>; north on I-25, see <a href="/albuquerque/">Albuquerque / I-40 · I-25</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Doña Ana, Luna &amp; Hidalgo Counties NM</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-10 in southern New Mexico</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Love’s #259, Pilot #266, Pilot #163, Flying J #690 and Love’s #276 say their stores are open 24 hours; Love’s #276 notes limited services and shorter weekend truck-care hours. TA Las Cruces and Petro Deming list CAT Scale among their amenities and say fuel is 24/7, but publish no 24-hour store statement, so we leave their scale hours blank. None of the seven publishes a CAT-staffing schedule. The ONE9 Dealer #1489 in Deming lists no amenities on Pilot’s page, so it is not here. Deming to Las Cruces (Exit 68 to Exit 132) is about 64 miles and Deming to Lordsburg (Exit 68 to Exit 24) about 44 miles with no other stop we have verified. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. New Mexico weighmaster rules differ from California — confirm ticket needs with your TO or licensing office. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>New Mexico ports of entry on I-10 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Las Cruces, Deming or Lordsburg with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all seven stops. North on I-25, Love’s #1045 Truth or Consequences and Love’s #726 Belen are on <a href="/belen-truth-or-consequences/">Belen / Truth or Consequences / I-25</a>; Los Lunas and Socorro are unchecked. Anthony, TX stops are outside this page. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/nm/las-cruces/loves-travel-stop-las-cruces-259">Love’s #259 Las Cruces</a> · <a href="https://locations.pilotflyingj.com/us/nm/las-cruces/2681-w-amador-ave">Pilot #266 Las Cruces</a> · <a href="https://www.ta-petro.com/location/nm/ta-las-cruces/">TA Las Cruces #0014</a> · <a href="https://www.ta-petro.com/location/nm/petro-deming/">Petro Deming #0385</a> · <a href="https://locations.pilotflyingj.com/us/nm/deming">ONE9 Dealer #1489 Deming</a> (no amenities listed) · <a href="https://locations.pilotflyingj.com/us/nm/lordsburg/1124-e-motel-dr">Pilot #163 Lordsburg</a> · <a href="https://locations.pilotflyingj.com/us/nm/lordsburg/11-old-hwy-70">Flying J #690 Lordsburg</a> · <a href="https://www.loves.com/locations/nm/lordsburg/loves-travel-stop-lordsburg-276">Love’s #276 Lordsburg</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/el-paso-santa-teresa/">El Paso / Anthony / Santa Teresa / I-10 public scales</a></li>
      <li><a href="/tucson-benson/">Tucson / Benson / I-10 public scales</a></li>
      <li><a href="/albuquerque/">Albuquerque / I-40 · I-25 public scales</a></li>
      <li><a href="/moriarty-santa-rosa/">Moriarty / Santa Rosa / I-40 public scales</a></li>
      <li><a href="/tucumcari-glenrio/">Tucumcari / Glenrio / I-40 public scales</a></li>
      <li><a href="/belen-truth-or-consequences/">Belen / Truth or Consequences / I-25 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(lcdl)


def moriarty_santa_rosa_body():
    order_cat = [
        "pilot-475-moriarty",
        "ta-moriarty-0229",
        "ta-santa-rosa-0023",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    msr = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(msr)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on east I-40 yet</h2>
    <p>We have not found a walk-up public scale house in Moriarty, Clines Corners or Santa Rosa with an operator page we can cite, and ScaleRegistry’s public-weighing page lists none in New Mexico. We are not inventing one from gravel yards, feed lots, landfill gate scales, or third-party trucker directories. All three stops below are CAT Scales at truck stops, verified on Pilot Flying J’s and TA Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Moriarty · Santa Rosa · I-40 · Torrance &amp; Guadalupe Counties NM · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales east of Albuquerque (Moriarty &amp; Santa Rosa, I-40)</h1>
    <p class="lede">Three CAT Scales verified on the operators’ <em>own</em> location pages on I-40 east of Albuquerque: Pilot #475 Moriarty (Exit 196), TA Moriarty #0229 (Exit 194) and TA Santa Rosa #0023 (Exit 277). Useful for U-Haul and PPM moves heading toward Amarillo, RVs and fifth-wheels on old Route 66, and horse and stock trailers crossing the eastern plains. West, see <a href="/albuquerque/">Albuquerque / I-40 · I-25</a> and <a href="/gallup-milan/">Gallup / Jamestown / Milan / I-40</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Torrance &amp; Guadalupe Counties NM</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-40 east of Albuquerque</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Pilot #475 includes CAT Scale in its store offerings and says Open 24 Hours. TA Moriarty and TA Santa Rosa list CAT Scale among their amenities, but the hours they print are restaurant hours, so we leave their scale hours blank. None of the three publishes a CAT-staffing schedule. The ONE9 Dealer #1422 in Moriarty (Exit 197) does not list a CAT Scale, so it is not here. Love’s #285 Santa Rosa (Exit 277) does not list CAT Scales among its amenities, so it is not here. East of Santa Rosa, Love’s #262 Tucumcari (Exit 333) and TA Glenrio (Exit 369) are on <a href="/tucumcari-glenrio/">Tucumcari / Glenrio / I-40</a>. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. New Mexico weighmaster rules differ from California — confirm ticket needs with your TO or licensing office. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>New Mexico ports of entry on I-40 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house between Moriarty and Tucumcari with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all three stops. Clines Corners stops are unchecked. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/nm/moriarty/305-w-abrahames-rd">Pilot #475 Moriarty</a> · <a href="https://locations.pilotflyingj.com/us/nm/moriarty/820-central-ave">ONE9 Dealer #1422 Moriarty</a> (no CAT listed) · <a href="https://www.ta-petro.com/location/nm/ta-moriarty/">TA Moriarty #0229</a> · <a href="https://www.ta-petro.com/location/nm/ta-santa-rosa/">TA Santa Rosa #0023</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/tucumcari-glenrio/">Tucumcari / Glenrio / I-40 public scales</a></li>
      <li><a href="/albuquerque/">Albuquerque / I-40 · I-25 public scales</a></li>
      <li><a href="/gallup-milan/">Gallup / Jamestown / Milan / I-40 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(msr)


def tucumcari_glenrio_body():
    order_cat = [
        "loves-262-tucumcari",
        "ta-glenrio-0471",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    tg = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(tg)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on I-40 near the Texas line yet</h2>
    <p>We have not found a walk-up public scale house in Tucumcari, San Jon or Glenrio with an operator page we can cite, and ScaleRegistry’s public-weighing page lists none in New Mexico. We are not inventing one from feed lots, gravel yards, landfill gate scales, or third-party trucker directories. Both stops below are CAT Scales at truck stops, verified on Love’s and TA Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Tucumcari · Glenrio · I-40 · Quay County NM · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-40 in eastern New Mexico (Tucumcari &amp; Glenrio)</h1>
    <p class="lede">Two CAT Scales verified on the operators’ <em>own</em> location pages on I-40 between Santa Rosa and the Texas line: Love’s #262 Tucumcari (Exit 333) and TA Glenrio #0471 (Exit 369, right at the state line). Useful for U-Haul and PPM moves to or from Amarillo and Cannon AFB country, RVs and fifth-wheels on old Route 66, and horse and stock trailers crossing the eastern plains. West, see <a href="/moriarty-santa-rosa/">Moriarty / Santa Rosa / I-40</a> and <a href="/albuquerque/">Albuquerque / I-40 · I-25</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Quay County NM</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-40 in eastern New Mexico</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Love’s #262 lists CAT Scales among its amenities and says its store and truck care are open 24 hours. TA Glenrio lists CAT Scale among its amenities, but the only hours it prints are restaurant hours (some days just “Call For Hours”), so we leave its scale hours blank — it is a remote stop, so call ahead. Neither publishes a CAT-staffing schedule. Love’s #285 Santa Rosa does not list CAT Scales, and we found no Pilot Flying J store page for Tucumcari, so neither is here. Tucumcari to Glenrio (Exit 333 to Exit 369) is about 36 miles; west of Tucumcari, the next verified CAT is TA Santa Rosa (Exit 277). 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh the tow vehicle for the trailer number. Do not unload horses at a truck stop. New Mexico weighmaster rules differ from California — confirm ticket needs with your TO or licensing office. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>New Mexico ports of entry on I-40 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Quay County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at both stops, and TA Glenrio’s store hours. San Jon stops are unchecked. Texas stops east of Glenrio (Vega, Amarillo) are outside this page. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/nm/tucumcari/loves-travel-stop-tucumcari-262">Love’s #262 Tucumcari</a> · <a href="https://www.ta-petro.com/location/nm/ta-glenrio/">TA Glenrio #0471</a> · <a href="https://www.loves.com/locations/nm/santa-rosa/loves-travel-stop-santa-rosa-285">Love’s #285 Santa Rosa</a> (no CAT listed) · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a></p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/amarillo/">Amarillo / I-40 (TX) public scales</a></li>
      <li><a href="/clovis-hobbs-eunice/">Clovis / Hobbs / Eunice (eastern NM) public scales</a></li>
      <li><a href="/moriarty-santa-rosa/">Moriarty / Santa Rosa / I-40 public scales</a></li>
      <li><a href="/albuquerque/">Albuquerque / I-40 · I-25 public scales</a></li>
      <li><a href="/gallup-milan/">Gallup / Jamestown / Milan / I-40 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(tg)


def belen_truth_or_consequences_body():
    order_cat = [
        "loves-726-belen",
        "loves-1045-truth-or-consequences",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    btc = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(btc)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on I-25 between Albuquerque and Las Cruces yet</h2>
    <p>We have not found a walk-up public scale house in Belen, Los Lunas, Socorro or Truth or Consequences with an operator page we can cite. We are not inventing one from feed lots, gravel yards, landfill gate scales, or third-party trucker directories. Both stops below are CAT Scales at truck stops, verified on Love’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Belen · Truth or Consequences · I-25 · Valencia &amp; Sierra Counties NM · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-25 in central New Mexico (Belen &amp; Truth or Consequences)</h1>
    <p class="lede">Two CAT Scales verified on Love’s <em>own</em> location pages on the roughly 220-mile stretch of I-25 between Albuquerque and Las Cruces: Love’s #726 Belen (Exit 191) and Love’s #1045 Truth or Consequences (Exit 79). Useful for U-Haul and PPM moves to or from Kirtland AFB, White Sands and Fort Bliss country, RVs and fifth-wheels headed for Elephant Butte, and horse and stock trailers on the Rio Grande corridor.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Valencia &amp; Sierra Counties NM</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-25 in central New Mexico</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Both Love’s pages list CAT Scales among their amenities and say the store is open 24 hours (Belen’s truck care runs 6 a.m. to 11 p.m.). Neither publishes a CAT-staffing schedule. Truth or Consequences is the only verified CAT stop in the roughly 110 miles between Belen and Las Cruces, so plan your weigh there if you are heading south. North of Belen, Albuquerque stops are on <a href="/albuquerque/">Albuquerque / I-40 · I-25</a>; south of Truth or Consequences, Las Cruces stops are on <a href="/las-cruces-deming-lordsburg/">Las Cruces / Deming / Lordsburg / I-10</a>. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>New Mexico ports of entry on I-25 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Valencia, Socorro or Sierra County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at both stops. Los Lunas and Socorro stops are unchecked. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/nm/belen/loves-travel-stop-belen-726">Love’s #726 Belen</a> · <a href="https://www.loves.com/locations/nm/truth-or-consequences/loves-travel-stop-truth-or-consequences-1045">Love’s #1045 Truth or Consequences</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/albuquerque/">Albuquerque / I-40 · I-25 public scales</a></li>
      <li><a href="/las-cruces-deming-lordsburg/">Las Cruces / Deming / Lordsburg / I-10 public scales</a></li>
      <li><a href="/moriarty-santa-rosa/">Moriarty / Santa Rosa / I-40 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(btc)


def el_paso_santa_teresa_body():
    order_cat = [
        "loves-817-santa-teresa",
        "loves-447-anthony-tx",
        "pilot-435-anthony-tx",
        "flyingj-728-el-paso",
        "petro-el-paso-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    eps = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(eps)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in El Paso yet</h2>
    <p>We have not found a walk-up public scale house in El Paso, Anthony, Socorro, Horizon City or Santa Teresa with an operator page we can cite. We are not inventing one from recycling yards, aggregate plants, landfill gate scales, or third-party trucker directories. All five stops below are CAT Scales at truck stops, verified on Love’s, Pilot Flying J’s and TA Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">El Paso · Anthony · Santa Teresa · I-10 · El Paso County TX &amp; Doña Ana County NM · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales around El Paso (Anthony, Santa Teresa &amp; Horizon Blvd)</h1>
    <p class="lede">Five CAT Scales verified on the operators’ <em>own</em> location pages around El Paso: Love’s #817 Santa Teresa on NM-136, Love’s #447 and Pilot #435 at I-10 Exit 0 in Anthony on the state line, and Flying J #728 and Petro El Paso at I-10 Exit 37 (Horizon Blvd) on the east side. Useful for U-Haul and PPM moves to or from Fort Bliss, RVs and fifth-wheels on I-10, and horse trailers headed to or from Sunland Park.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · El Paso County TX · Doña Ana County NM</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales around El Paso</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Both Love’s pages and both Pilot Flying J pages list a CAT Scale and say the store is open 24 hours; Petro El Paso lists a CAT Scale and 24/7 fuel but no 24-hour store statement. None publishes a CAT-staffing schedule. Flying J #724 in Anthony (I-10 Exit 0) also lists a CAT Scale but Pilot shows it as temporarily closed, so it is not listed here. Anthony and Horizon Blvd are about 37 miles apart on I-10: west-side and Fort Bliss moves can use either, eastbound trips leaving town should weigh at Exit 37. Northwest on I-10, Las Cruces stops are on <a href="/las-cruces-deming-lordsburg/">Las Cruces / Deming / Lordsburg / I-10</a>. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle inspection sites, the New Mexico port of entry at Anthony, and the border commercial crossings at Santa Teresa and Ysleta are for commercial vehicles and international freight — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in El Paso County or southern Doña Ana County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all five stops, and Petro El Paso’s store hours. Flying J #724 Anthony once it reopens. Clint, Fabens, Van Horn and Fort Hancock stops east on I-10 are unchecked. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/nm/santa-teresa/loves-travel-stop-santa-teresa-817">Love’s #817 Santa Teresa</a> · <a href="https://www.loves.com/locations/tx/anthony/loves-travel-stop-anthony-447">Love’s #447 Anthony</a> · <a href="https://pilotcompany.com/locations/us/tx/anthony/2015-antonio-st">Pilot #435 Anthony</a> · <a href="https://pilotcompany.com/locations/us/tx/el-paso/1301-horizon-blvd">Flying J #728 El Paso</a> · <a href="https://www.ta-petro.com/location/tx/petro-el-paso/">Petro El Paso</a> · <a href="https://pilotcompany.com/locations/us/tx/anthony/3001-mountain-pass-blvd">Flying J #724 Anthony</a> (temporarily closed) · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/las-cruces-deming-lordsburg/">Las Cruces / Deming / Lordsburg / I-10 public scales</a></li>
      <li><a href="/amarillo/">Amarillo / I-40 public scales</a></li>
      <li><a href="/van-horn-fort-stockton-pecos/">Van Horn / Fort Stockton / Pecos public scales</a></li>
      <li><a href="/belen-truth-or-consequences/">Belen / Truth or Consequences / I-25 public scales</a></li>
      <li><a href="/clovis-hobbs-eunice/">Clovis / Hobbs / Eunice (eastern NM) public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(eps)


def van_horn_fort_stockton_pecos_body():
    order_cat = [
        "pilot-209-van-horn-tx",
        "flyingj-553-fort-stockton-tx",
        "loves-542-fort-stockton-tx",
        "pilot-1146-pecos-tx",
        "flyingj-736-pecos-tx",
        "loves-492-pecos-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Far West Texas yet</h2>
    <p>We have not found a walk-up public scale house in Van Horn, Fort Stockton or Pecos with an operator page we can cite. We are not inventing one from oilfield yards, cotton gins, feedlots, aggregate plants, or third-party trucker directories. All six stops below are CAT Scales at truck stops, verified on Love’s and Pilot Flying J’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Van Horn · Fort Stockton · Pecos · I-10 · I-20 · Culberson, Pecos and Reeves Counties TX · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in Far West Texas: Van Horn, Fort Stockton and Pecos</h1>
    <p class="lede">Six CAT Scales verified on the operators’ <em>own</em> location pages across the long empty stretch east of El Paso: Pilot #209 at Van Horn (I-10 Exit 140A), Flying J #553 (Exit 259) and Love’s #542 (Exit 261) at Fort Stockton, and Pilot #1146 (I-20 Exit 39), Flying J #736 and Love’s #492 (both I-20 Exit 42) at Pecos. Useful for U-Haul and PPM moves on I-10 or I-20, RVs and fifth-wheels headed to Big Bend or Carlsbad, and horse and stock trailers in ranch country.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Culberson, Pecos and Reeves Counties TX</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales in Van Horn, Fort Stockton and Pecos</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Every page here lists a CAT Scale and says the store is open 24 hours; none publishes a CAT-staffing schedule. Distances are long out here: Van Horn is about 120 miles east of El Paso, Fort Stockton about 120 miles past that on I-10, and Pecos sits on I-20 about 55 miles north of Fort Stockton by US-285. Love’s #256 in Van Horn (Exit 140B) lists no CAT Scale, so Pilot #209 is the only verified scale there. West on I-10, see <a href="/el-paso-santa-teresa/">El Paso / Anthony / Santa Teresa</a>. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle enforcement sites, roadside inspection pull-offs, and Border Patrol checkpoints on I-10 and US-90 are not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Culberson, Pecos or Reeves County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all six stops. Sierra Blanca, Fort Hancock, Balmorhea, Orla and Kermit are unchecked. East on I-20, Monahans, Odessa, Midland and Big Spring are on <a href="/odessa-midland-big-spring/">their own page</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://pilotcompany.com/locations/us/tx/van-horn/501-van-horn-dr">Pilot #209 Van Horn</a> · <a href="https://pilotcompany.com/locations/us/tx/fort-stockton/2571-n-front-st">Flying J #553 Fort Stockton</a> · <a href="https://www.loves.com/locations/tx/fort-stockton/loves-travel-stop-fort-stockton-542">Love’s #542 Fort Stockton</a> · <a href="https://pilotcompany.com/locations/us/tx/pecos/2500-s-bickley-ave">Pilot #1146 Pecos</a> · <a href="https://pilotcompany.com/locations/us/tx/pecos/100-e-pinehurst-st">Flying J #736 Pecos</a> · <a href="https://www.loves.com/locations/tx/pecos/loves-travel-stop-pecos-492">Love’s #492 Pecos</a> · <a href="https://www.loves.com/locations/tx/van-horn/loves-travel-stop-van-horn-256">Love’s #256 Van Horn</a> (no CAT) · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/odessa-midland-big-spring/">Monahans / Odessa / Midland / Big Spring / I-20 public scales</a></li>
      <li><a href="/el-paso-santa-teresa/">El Paso / Anthony / Santa Teresa / I-10 public scales</a></li>
      <li><a href="/clovis-hobbs-eunice/">Clovis / Hobbs / Eunice (eastern NM) public scales</a></li>
      <li><a href="/amarillo/">Amarillo / I-40 public scales</a></li>
      <li><a href="/las-cruces-deming-lordsburg/">Las Cruces / Deming / Lordsburg / I-10 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)


def odessa_midland_big_spring_body():
    order_cat = [
        "pilot-1205-monahans-tx",
        "pilot-1161-odessa-tx",
        "loves-339-odessa-tx",
        "flyingj-580-odessa-tx",
        "pilot-257-midland-tx",
        "pilot-1145-midland-tx",
        "loves-623-midland-tx",
        "flyingj-1033-midland-tx",
        "loves-976-big-spring-tx",
        "ta-big-spring-tx",
        "pilot-559-big-spring-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in the Permian Basin yet</h2>
    <p>We have not found a walk-up public scale house in Monahans, Odessa, Midland or Big Spring with an operator page we can cite. We are not inventing one from oilfield service yards, frac-sand or aggregate plants, cotton gins, scrap yards, or third-party trucker directories. All eleven stops below are CAT Scales at truck stops, verified on Love’s, Pilot Flying J’s and TA Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Monahans · Odessa · Midland · Big Spring · I-20 · Ward, Ector, Midland and Howard Counties TX · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-20 in the Permian Basin: Monahans, Odessa, Midland and Big Spring</h1>
    <p class="lede">Eleven CAT Scales verified on the operators’ <em>own</em> location pages along about 100 miles of I-20: Pilot #1205 at Monahans (Exit 86); Pilot #1161 (Exit 108), Love’s #339 (Exit 115) and Flying J #580 (Exit 121) at Odessa; Pilot #257 (Exit 126), Love’s #623 (Exit 131), Flying J #1033 (Exit 137B) and Pilot #1145 (TX-191) at Midland; and Love’s #976 (Exit 176), TA (Exit 177) and Pilot #559 (Exit 178) at Big Spring. Useful for U-Haul and PPM moves in and out of Midland–Odessa, RVs and fifth-wheels crossing West Texas, and horse and stock trailers.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Ward, Ector, Midland and Howard Counties TX</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales in Monahans, Odessa, Midland and Big Spring</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. All three Love’s pages and all seven Pilot Flying J pages list a CAT Scale and say the store is open 24 hours; TA Big Spring lists a CAT Scale and 24/7 fuel but no 24-hour store statement. None publishes a CAT-staffing schedule. Pilot #1145 sits on TX-191 between the two cities rather than on I-20. Not every Pilot here has a scale: Pilot #1227 Pyote (Exit 66), Pilot #1207 Monahans (Business I-20 &amp; TX-464), Pilot #1209 Midland (Exit 136, Rankin Hwy), and Pilot #1354 and #1143 in Odessa (US-385 and TX-302) list no CAT on their own pages, so they are not here. West on I-20 toward Pecos, see <a href="/van-horn-fort-stockton-pecos/">Van Horn / Fort Stockton / Pecos</a>. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle enforcement sites and roadside inspection pull-offs on I-20 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Ward, Ector, Midland or Howard County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all eleven stops, and TA Big Spring’s store hours. Kermit, Andrews, Stanton and Snyder are unchecked. East on I-20, Sweetwater, Tye, Baird, Cisco and Ranger are on <a href="/sweetwater-abilene-cisco/">their own page</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://pilotcompany.com/locations/us/tx/monahans/4840-e-i-20">Pilot #1205 Monahans</a> · <a href="https://pilotcompany.com/locations/us/tx/odessa/3145-meteor-crater-rd">Pilot #1161 Odessa</a> · <a href="https://www.loves.com/locations/tx/odessa/loves-travel-stop-odessa-339">Love’s #339 Odessa</a> · <a href="https://pilotcompany.com/locations/us/tx/odessa/5900-e-i-20">Flying J #580 Odessa</a> · <a href="https://pilotcompany.com/locations/us/tx/midland/4015-s-fm-1788">Pilot #257 Midland</a> · <a href="https://pilotcompany.com/locations/us/tx/midland/11501-tx-191-e">Pilot #1145 Midland</a> · <a href="https://www.loves.com/locations/tx/midland/loves-travel-stop-midland-623">Love’s #623 Midland</a> · <a href="https://pilotcompany.com/locations/us/tx/midland/3302-garden-city-hwy">Flying J #1033 Midland</a> · <a href="https://www.loves.com/locations/tx/big-spring/loves-travel-stop-big-spring-976">Love’s #976 Big Spring</a> · <a href="https://www.ta-petro.com/location/tx/ta-big-spring/">TA Big Spring</a> · <a href="https://pilotcompany.com/locations/us/tx/big-spring/706-e-i-20-frontage-rd">Pilot #559 Big Spring</a> · no CAT: <a href="https://pilotcompany.com/locations/us/tx/pyote/164-fm-1927">Pilot #1227</a>, <a href="https://pilotcompany.com/locations/us/tx/monahans/101-s-loop-464-rd">Pilot #1207</a>, <a href="https://pilotcompany.com/locations/us/tx/midland/2810-rankin-hwy">Pilot #1209</a>, <a href="https://pilotcompany.com/locations/us/tx/odessa/6001-us-385">Pilot #1354</a>, <a href="https://pilotcompany.com/locations/us/tx/odessa/4200-tx-302">Pilot #1143</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/sweetwater-abilene-cisco/">Sweetwater / Abilene / Cisco / I-20 public scales</a></li>
      <li><a href="/van-horn-fort-stockton-pecos/">Van Horn / Fort Stockton / Pecos public scales</a></li>
      <li><a href="/clovis-hobbs-eunice/">Clovis / Hobbs / Eunice (eastern NM) public scales</a></li>
      <li><a href="/amarillo/">Amarillo / I-40 public scales</a></li>
      <li><a href="/el-paso-santa-teresa/">El Paso / Anthony / Santa Teresa / I-10 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)


def sweetwater_abilene_cisco_body():
    order_cat = [
        "loves-475-sweetwater-tx",
        "ta-0426-sweetwater-tx",
        "flyingj-738-tye-tx",
        "loves-610-baird-tx",
        "flyingj-551-cisco-tx",
        "loves-270-ranger-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house between Sweetwater and Ranger yet</h2>
    <p>We have not found a walk-up public scale house in Sweetwater, Abilene, Tye, Baird, Cisco or Ranger with an operator page we can cite. We are not inventing one from cotton gins, aggregate plants, scrap yards, landfill gate scales, or third-party trucker directories. All six stops below are CAT Scales at truck stops, verified on Love’s, Pilot Flying J’s and TA Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Sweetwater · Tye · Abilene · Baird · Cisco · Ranger · I-20 · Nolan, Taylor, Callahan and Eastland Counties TX · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-20 from Sweetwater through Abilene to Cisco and Ranger</h1>
    <p class="lede">Six CAT Scales verified on the operators’ <em>own</em> location pages along about 110 miles of I-20 east of Big Spring: Love’s #475 and TA #0426 at Sweetwater (Exit 242); Flying J #738 at Tye / Abilene (Exit 277); Love’s #610 at Baird (Exit 307); Flying J Dealer #551 at Cisco (Exit 330); and Love’s #270 at Ranger (Exit 349). Useful for U-Haul and PPM moves around Abilene, RVs and fifth-wheels crossing central West Texas, and horse and stock trailers.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Nolan, Taylor, Callahan and Eastland Counties TX</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales in Sweetwater, Abilene, Cisco and Ranger</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. All three Love’s pages and both Flying J pages list a CAT Scale and say the store is open 24 hours; TA Sweetwater lists a CAT Scale and 24/7 fuel but no 24-hour store statement. None publishes a CAT-staffing schedule. Flying J #738 sits at Exit 277 in Tye (Pilot files the store under Abilene). West on I-20 toward Midland–Odessa, see <a href="/odessa-midland-big-spring/">Monahans / Odessa / Midland / Big Spring</a>. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle enforcement sites and roadside inspection pull-offs on I-20 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Nolan, Taylor, Callahan or Eastland County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all six stops, and TA Sweetwater’s store hours. Snyder, Merkel, Clyde and Eastland are unchecked. East on I-20, Weatherford is on <a href="/weatherford-fort-worth/">its own page</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/tx/sweetwater/loves-travel-stop-sweetwater-475">Love’s #475 Sweetwater</a> · <a href="https://www.ta-petro.com/location/tx/ta-sweetwater/">TA Sweetwater #0426</a> · <a href="https://pilotcompany.com/locations/us/tx/abilene/i-20-exit-277-101-n-fm-707">Flying J #738 Tye</a> · <a href="https://www.loves.com/locations/tx/baird/loves-travel-stop-baird-610">Love’s #610 Baird</a> · <a href="https://pilotcompany.com/locations/us/tx/cisco/16851-i-20-frontage-rd">Flying J Dealer #551 Cisco</a> · <a href="https://www.loves.com/locations/tx/ranger/loves-travel-stop-ranger-270">Love’s #270 Ranger</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/weatherford-fort-worth/">Weatherford / Fort Worth west / I-20 public scales</a></li>
      <li><a href="/odessa-midland-big-spring/">Monahans / Odessa / Midland / Big Spring / I-20 public scales</a></li>
      <li><a href="/van-horn-fort-stockton-pecos/">Van Horn / Fort Stockton / Pecos public scales</a></li>
      <li><a href="/amarillo/">Amarillo / I-40 public scales</a></li>
      <li><a href="/el-paso-santa-teresa/">El Paso / Anthony / Santa Teresa / I-10 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)



def fort_worth_denton_body():
    order_cat = [
        "loves-281-fort-worth-tx",
        "pilot-434-fort-worth-tx",
        "ta-0266-denton-tx",
        "loves-609-denton-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this stretch yet</h2>
    <p>We have not found a walk-up public scale house in Fort Worth or Denton with an operator page we can cite. We are not inventing one from aggregate yards, concrete plants, scrap yards, or third-party trucker directories. All four stops below are CAT Scales at truck stops, verified on Love’s, Pilot’s and TA’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Fort Worth · Alliance · Denton · I-35W · I-35 · Tarrant and Denton Counties TX · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-35W from south Fort Worth to Denton, Texas</h1>
    <p class="lede">Four CAT Scales verified on the operators’ <em>own</em> location pages along the I-35W corridor: Love’s #281 at Exit 40 on the south side of Fort Worth, Pilot #434 at Exit 65 by Alliance, and TA #0266 and Love’s #609 facing each other at Exit 471 in Denton. Useful for U-Haul and PPM moves around the Metroplex (including Naval Air Station Fort Worth JRB households), RVs and fifth-wheels heading north toward Oklahoma, and horse and stock trailers.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Tarrant and Denton Counties TX</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-35W in Fort Worth and Denton</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Both Love’s pages list CAT Scales and say the store is open 24 hours; Pilot #434 lists a CAT Scale and says it is open 24 hours; TA Denton lists a CAT Scale but publishes only 24/7 fuel and restaurant hours, with no 24-hour store statement. None publishes a CAT-staffing schedule. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle enforcement sites and roadside inspection pull-offs on I-35W, I-35, I-20 and I-820 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Tarrant or Denton County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all four stops. TA Denton store hours. Independent truck stops in Haltom City and Saginaw (Fuel City mentions CAT scales in general terms on its site, but not per location) are not listed until a store page names a CAT Scale. South Dallas and I-35E stops are on <a href="/south-dallas-ellis-county/">South Dallas / Red Oak / Italy</a>; I-35 south of the split is on <a href="/hillsboro-waco/">Hillsboro / Waco / Troy</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/tx/fort-worth/loves-travel-stop-fort-worth-281">Love’s #281 Fort Worth</a> · <a href="https://pilotcompany.com/locations/us/tx/fort-worth/2400-alliance-gateway-fwy">Pilot #434 Fort Worth</a> · <a href="https://www.ta-petro.com/location/tx/ta-denton/">TA Denton #0266</a> · <a href="https://www.loves.com/locations/tx/denton/loves-travel-stop-denton-609">Love’s #609 Denton</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/hillsboro-waco/">Hillsboro / Waco / Troy / I-35 public scales</a></li>
      <li><a href="/south-dallas-ellis-county/">South Dallas / Red Oak / Italy / I-35E · I-45 public scales</a></li>
      <li><a href="/decatur-rhome-bridgeport/">Decatur / Rhome / Bridgeport / US-287 public scales</a></li>
      <li><a href="/weatherford-fort-worth/">Weatherford / Fort Worth west / I-20 public scales</a></li>
      <li><a href="/childress-wichita-falls/">Childress / Quanah / Vernon / Wichita Falls / US-287 public scales</a></li>
      <li><a href="/sweetwater-abilene-cisco/">Sweetwater / Abilene / Cisco / I-20 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def corsicana_buffalo_huntsville_body():
    order_cat = [
        "pilot-1283-corsicana-tx",
        "ta-express-0290-fairfield-tx",
        "pilot-1028-buffalo-tx",
        "pilot-234-huntsville-tx",
        "loves-468-willis-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Navarro, Freestone, Leon, Walker or Montgomery County with an operator page we can cite. We are not inventing one from aggregate yards, feed mills, scrap yards, or third-party trucker directories. All five stops below are CAT Scales at truck stops, verified on Pilot’s, TA’s and Love’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Corsicana · Fairfield · Buffalo · Huntsville · Willis · I-45 · Navarro, Freestone, Leon, Walker and Montgomery Counties TX · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-45 between Dallas and Houston: Corsicana, Fairfield, Buffalo, Huntsville and Willis, Texas</h1>
    <p class="lede">Five CAT Scales verified on the operators’ <em>own</em> location pages, north to south: Pilot #1283 in Corsicana (I-45 at TX-31), TA Express #0290 in Fairfield (I-45 Exit 198), Pilot #1028 in Buffalo (I-45 Exit 178), Pilot #234 in Huntsville (I-45 Exit 118) and Love’s #468 in Willis (I-45 Exit 95). Useful for U-Haul and PPM moves between Dallas and Houston, RVs and fifth-wheels running I-45, and horse and stock trailers.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Navarro, Freestone, Leon, Walker and Montgomery Counties TX</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-45 from Corsicana to Willis</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, north to south. All three Pilot pages say open 24 hours, and Love’s #468 says the store is open 24 hours. The TA Express Fairfield page says fuel is available 24/7 but publishes no store-hours statement. None publishes a CAT-staffing schedule. Pilot does not mark Huntsville #234 RV-friendly. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle enforcement sites and roadside inspection pull-offs on I-45 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Navarro, Freestone, Leon, Walker or Montgomery County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all five stops. TA Express Fairfield store hours. Not listed because their own pages name no CAT Scale: Love’s #288 Fairfield (I-45 Exit 198) and TA Express Huntsville #0442 (I-45 Exit 118). Centerville, Madisonville, Streetman, Richland and Wortham: no Pilot, Love’s or TA store pages found. North of Corsicana, I-45 continues on <a href="/south-dallas-ellis-county/">South Dallas / Red Oak / Italy</a> (Love’s #721 Alma, Love’s #331 Hutchins). Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://pilotcompany.com/locations/us/tx/corsicana/4750-i-45-s">Pilot #1283 Corsicana</a> · <a href="https://www.ta-petro.com/location/tx/ta-express-fairfield/">TA Express Fairfield #0290</a> · <a href="https://pilotcompany.com/locations/us/tx/buffalo/2605-w-commerce-st">Pilot #1028 Buffalo</a> · <a href="https://pilotcompany.com/locations/us/tx/huntsville/639-tx-75">Pilot #234 Huntsville</a> · <a href="https://www.loves.com/locations/tx/willis/loves-travel-stop-willis-468">Love’s #468 Willis</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/south-dallas-ellis-county/">South Dallas / Red Oak / Italy / I-35E · I-45 public scales</a></li>
      <li><a href="/hillsboro-waco/">Hillsboro / Waco / Troy / I-35 public scales</a></li>
      <li><a href="/rockwall-terrell-van/">Rockwall / Terrell / Canton / Van / I-30 · I-20 public scales</a></li>
      <li><a href="/fort-worth-denton/">Fort Worth / Denton / I-35W public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def sulphur_springs_texarkana_body():
    order_cat = [
        "pilot-367-caddo-mills-tx",
        "pilot-157-sulphur-springs-tx",
        "loves-738-sulphur-springs-tx",
        "loves-279-mount-vernon-tx",
        "loves-852-new-boston-tx",
        "pilot-1284-nash-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Hunt, Hopkins, Franklin or Bowie County with an operator page we can cite. We are not inventing one from gravel yards, feed mills, poultry plants, scrap yards, or third-party trucker directories. All six stops below are CAT Scales at truck stops, verified on Pilot’s and Love’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Caddo Mills · Sulphur Springs · Mount Vernon · New Boston · Texarkana · I-30 · Hunt, Hopkins, Franklin and Bowie Counties TX · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-30 from Caddo Mills to Sulphur Springs and Texarkana, Texas</h1>
    <p class="lede">Six CAT Scales verified on the operators’ <em>own</em> location pages along I-30 between Dallas and the Arkansas line, west to east: Pilot #367 at Caddo Mills (Exit 87 westbound / 85 eastbound), Pilot #157 and Love’s #738 together in Sulphur Springs (Exit 122), Love’s #279 in Mount Vernon (Exit 147), Love’s #852 in New Boston (Exit 199) and Pilot #1284 in Nash on the west side of Texarkana (Exit 218). Useful for U-Haul and PPM moves between Dallas and Arkansas or Red River Army Depot, RVs and fifth-wheels on I-30, and horse and stock trailers.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Hunt, Hopkins, Franklin and Bowie Counties TX</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-30 from Caddo Mills to Texarkana</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, west to east. All three Love’s pages say the store is open 24 hours, and all three Pilot pages say open 24 hours. None publishes a CAT-staffing schedule. Sulphur Springs has two CAT stops at the same exit, across Hillcrest Dr from each other. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle enforcement sites and roadside inspection pull-offs on I-30 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Hunt, Hopkins, Franklin or Bowie County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all six stops. Not listed because their own pages name no CAT Scale: TA Express Mount Vernon #0286 (I-30 Exit 147), ONE9 Dealer #1518 Mount Pleasant (2428 W Ferguson Rd) and Pilot Dealer #1247 New Boston (I-30 Exit 199, 1888 US-82). Pilot lists no stores in Mount Vernon, Cumby, Commerce or Texarkana proper. West of Caddo Mills, I-30 continues on <a href="/rockwall-terrell-van/">Rockwall / Terrell / Canton / Van</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://pilotcompany.com/locations/us/tx/caddo-mills/2226-fm-1903">Pilot #367 Caddo Mills</a> · <a href="https://pilotcompany.com/locations/us/tx/sulphur-springs/1200-hillcrest-dr-s">Pilot #157 Sulphur Springs</a> · <a href="https://www.loves.com/locations/tx/sulphur-springs/loves-travel-stop-sulphur-springs-738">Love’s #738 Sulphur Springs</a> · <a href="https://www.loves.com/locations/tx/mount-vernon/loves-travel-stop-mount-vernon-279">Love’s #279 Mount Vernon</a> · <a href="https://www.loves.com/locations/tx/new-boston/loves-travel-stop-new-boston-852">Love’s #852 New Boston</a> · <a href="https://pilotcompany.com/locations/us/tx/nash/1955-n-kings-hwy">Pilot #1284 Nash</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/rockwall-terrell-van/">Rockwall / Terrell / Canton / Van / I-30 · I-20 public scales</a></li>
      <li><a href="/south-dallas-ellis-county/">South Dallas / Red Oak / Italy / I-35E · I-45 public scales</a></li>
      <li><a href="/fort-worth-denton/">Fort Worth / Denton / I-35W public scales</a></li>
      <li><a href="/corsicana-buffalo-huntsville/">Corsicana / Fairfield / Buffalo / Huntsville / I-45 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def ozark_dothan_body():
    order_cat = [
        "loves-566-ozark-al",
        "flying-j-603-dothan-al",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Dale, Houston, Coffee or Henry County with an operator page we can cite. We are not inventing one from peanut and grain elevators, timber mills, scrap yards, or third-party trucker directories. The City of Dothan’s own landfill page says its sanitary landfill is closed, so it is not listed. Both stops below are CAT Scales at truck stops, verified on Love’s and Pilot Company’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Ozark · Dothan · US-231 · US-431 · Wiregrass · Southeast Alabama · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Ozark and Dothan, Alabama</h1>
    <p class="lede">Two CAT Scales verified on the operators’ <em>own</em> location pages in the Wiregrass of southeast Alabama: Love’s #566 on US-231 at AL-123 on the south side of Ozark, and Flying J #603 on the Ross Clark Circle at US-231 &amp; US-431 in Dothan. Useful for U-Haul and PPM moves around Ozark, Enterprise and Dothan, boat trailers headed for Lake Eufaula or the Florida Panhandle on US-231, snowbird RVs between Montgomery and Panama City, and horse and livestock trailers across Dale and Houston Counties.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Dale and Houston Counties AL</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on US-231 at Ozark and Dothan</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, north to south on US-231. Love’s Ozark says Store Open 24-hours (Truck Care 6 a.m. – 11 p.m.); Flying J Dothan says Open 24 Hours. Neither publishes a CAT-staffing schedule. Both list an RV dump; Flying J also lists RV parking spaces and Pilot flags it RV-friendly. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Alabama commercial vehicle enforcement weigh stations and inspection pull-offs on US-231 and US-431 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Dale, Houston, Coffee, Geneva, Henry or Barbour County with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at both stops. Pilot Company’s other Ozark store (#1481, 3934 US-231) is a ONE9 fuel-network dealer whose own page lists no CAT Scale, so it is not listed. Love’s, Pilot and TA / Petro publish no store in Enterprise, Eufaula, Troy, Abbeville or Andalusia. Independent truck stops publish no CAT Scale on a page of their own, so they are not listed. North on US-231 to Montgomery and I-65 / I-85, see <a href="/clanton-montgomery-shorter/">Clanton / Hope Hull / Montgomery / Shorter</a>; west to I-65 and the Gulf, see <a href="/mobile-theodore-robertsdale/">Mobile / Theodore / Robertsdale / Evergreen</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/al/ozark/loves-travel-stop-ozark-566">Love’s #566 Ozark</a> · <a href="https://pilotcompany.com/locations/us/al/dothan/2190-ross-clark-cir">Flying J #603 Dothan</a> · <a href="https://www.dothan.org/317/Landfill">City of Dothan landfill page</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/clanton-montgomery-shorter/">Clanton / Hope Hull / Montgomery / Shorter / I-65 · I-85 public scales (AL)</a></li>
      <li><a href="/mobile-theodore-robertsdale/">Mobile / Satsuma / Theodore / Robertsdale / Evergreen / I-10 · I-65 public scales (AL)</a></li>
      <li><a href="/eutaw-tuscaloosa-birmingham/">Eutaw / Tuscaloosa / McCalla / Birmingham / I-20 · I-59 · I-65 public scales (AL)</a></li>
      <li><a href="/cullman-falkville-decatur/">Cullman / Falkville / Decatur / Tuscumbia / I-65 · US-72 public scales (AL)</a></li>
      <li><a href="/moody-lincoln-heflin/">Moody / Lincoln / Heflin / Gadsden / I-20 · I-59 public scales (AL)</a></li>
      <li><a href="/gulfport-biloxi-moss-point/">Poplarville / Picayune / Gulfport / Biloxi / Moss Point / I-59 · I-10 public scales (MS)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def mobile_theodore_robertsdale_body():
    order_cat = [
        "loves-225-evergreen-al",
        "pilot-75-satsuma-al",
        "loves-624-prichard-al",
        "ta-0054-grand-bay-al",
        "loves-846-irvington-al",
        "pilot-302-theodore-al",
        "ta-0989-robertsdale-al",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Mobile, Baldwin or Conecuh County with an operator page we can cite. We are not inventing one from port terminals, timber and paper mills, scrap yards, or third-party trucker directories. All seven stops below are CAT Scales at truck stops, verified on Love’s, Pilot Company’s and TA’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Mobile · Satsuma · Prichard · Grand Bay · Theodore · Robertsdale · Evergreen · I-10 · I-65 · Alabama Gulf Coast · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Mobile, Theodore, Robertsdale and Evergreen, Alabama</h1>
    <p class="lede">Seven CAT Scales verified on the operators’ <em>own</em> location pages on the Alabama Gulf Coast and the south end of I-65: Love’s #225 at Exit 93 in Evergreen, Pilot #75 at Exit 19 in Satsuma, and Love’s #624 at Exit 8 in Prichard on I-65; and on I-10 from the Mississippi line, TA Mobile at Exit 4 in Grand Bay, Love’s #846 at Exit 10 in Irvington, Pilot #302 at Exit 13 in Theodore, and TA Robertsdale at Exit 53 across Mobile Bay in Baldwin County. Useful for U-Haul and PPM moves around Mobile and the Coast Guard and shipyard bases, boat trailers headed for Dauphin Island, Gulf Shores and Orange Beach, snowbird RVs on I-10, and horse trailers in Baldwin and Conecuh County.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Mobile, Baldwin and Conecuh Counties AL</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-65 from Evergreen to Prichard and on I-10 from Grand Bay to Robertsdale</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, north to south on I-65, then west to east on I-10. All three Love’s pages say Store Open 24-hours (Truck Care is listed 24 hours at Irvington and 6 a.m. – 11 p.m. at Evergreen and Prichard); both Pilot pages say Open 24 Hours, but Pilot #302 Theodore also posted “Store enhancements underway – some amenities temporarily unavailable” on 3 Dec 2026, so call ahead there. The two TA pages sell fuel 24/7 but give no store-hours statement. None publishes a CAT-staffing schedule. Love’s Prichard and Irvington list an RV dump; Love’s Evergreen lists RV hookups and RV parking but no dump; Pilot flags both of its stores RV-friendly; the TA pages list no RV dump. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Alabama commercial vehicle enforcement weigh stations and inspection pull-offs on I-10 and I-65 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Port of Mobile terminal scales are for terminal freight, not walk-up customers. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Mobile, Baldwin, Escambia, Monroe or Conecuh County with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at all seven stops, and store hours at both TA stops. Love’s #206 Loxley (I-10 Exit 44) lists CAT Scales but its own page carries a “This location has limited services” banner, so it is held until that clears (rechecked 4 Dec 2026 — banner still up). Love’s, Pilot and TA publish no other store on I-65 between Hope Hull and Evergreen or between Evergreen and Satsuma, and none in Daphne, Spanish Fort, Foley, Gulf Shores or Bay Minette. Independent truck stops publish no CAT Scale on a page of their own, so they are not listed. East to Ozark and Dothan in the Wiregrass, see <a href="/ozark-dothan/">Ozark / Dothan</a>. North on I-65 to Montgomery and east on I-85, see <a href="/clanton-montgomery-shorter/">Clanton / Hope Hull / Montgomery / Shorter</a>; west on I-10 into Mississippi, see <a href="/gulfport-biloxi-moss-point/">Poplarville / Picayune / Gulfport / Biloxi / Moss Point</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/al/evergreen/loves-travel-stop-evergreen-225">Love’s #225 Evergreen</a> · <a href="https://pilotcompany.com/locations/us/al/satsuma/6109-us-43-s">Pilot #75 Satsuma</a> · <a href="https://www.loves.com/locations/al/prichard/loves-travel-stop-prichard-624">Love’s #624 Prichard</a> · <a href="https://www.ta-petro.com/location/al/ta-mobile/">TA Mobile #0054</a> · <a href="https://www.loves.com/locations/al/irvington/loves-travel-stop-irvington-846">Love’s #846 Irvington</a> · <a href="https://pilotcompany.com/locations/us/al/theodore/6955-theodore-dawes-rd">Pilot #302 Theodore</a> · <a href="https://www.ta-petro.com/location/al/ta-robertsdale/">TA Robertsdale #0989</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/ozark-dothan/">Ozark / Dothan / Wiregrass / US-231 public scales (AL)</a></li>
      <li><a href="/clanton-montgomery-shorter/">Clanton / Hope Hull / Montgomery / Shorter / I-65 · I-85 public scales (AL)</a></li>
      <li><a href="/gulfport-biloxi-moss-point/">Poplarville / Picayune / Gulfport / Biloxi / Moss Point / I-59 · I-10 public scales (MS)</a></li>
      <li><a href="/eutaw-tuscaloosa-birmingham/">Eutaw / Tuscaloosa / McCalla / Birmingham / I-20 · I-59 · I-65 public scales (AL)</a></li>
      <li><a href="/cullman-falkville-decatur/">Cullman / Falkville / Decatur / Tuscumbia / I-65 · US-72 public scales (AL)</a></li>
      <li><a href="/baton-rouge-hammond-slidell/">Port Allen / Baton Rouge / Hammond / Slidell / I-10 · I-12 public scales (LA)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def clanton_montgomery_shorter_body():
    order_cat = [
        "loves-368-clanton-al",
        "ta-0539-montgomery-al",
        "loves-718-hope-hull-al",
        "flying-j-604-hope-hull-al",
        "loves-577-shorter-al",
        "petro-0505-shorter-al",
        "pilot-1436-tuskegee-al",
        "one9-1365-cusseta-al",
        "loves-774-smiths-station-al",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Chilton, Montgomery, Lowndes, Macon, Chambers or Lee County with an operator page we can cite. We are not inventing one from quarries, timber and feed mills, scrap yards, or third-party trucker directories. All nine stops below are CAT Scales at truck stops, verified on Love’s, Pilot Company’s and TA / Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Clanton · Hope Hull · Montgomery · Shorter · Tuskegee · Auburn · I-65 · I-85 · Alabama · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Clanton, Montgomery, Shorter and Auburn, Alabama</h1>
    <p class="lede">Nine CAT Scales verified on the operators’ <em>own</em> location pages in central and east Alabama: on I-65 south of Birmingham, Love’s #368 at Exit 208 in Clanton, TA Montgomery at Exit 168, and Love’s #718 and Flying J #604 at Exit 158 in Hope Hull; on I-85 toward Atlanta, Love’s #577 and Petro at Exit 22 in Shorter, Pilot #1436 at Exit 38 in Tuskegee, and ONE9 #1365 at Exit 70 in Cusseta; plus Love’s #774 on US-280 / US-431 in Smiths Station near Phenix City. Useful for U-Haul and PPM moves around Maxwell AFB and Fort Moore, Auburn move-ins, boat trailers on Lake Martin and Lake Jordan, RVs on the I-65 run to the Gulf, and horse trailers across the Black Belt.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Chilton, Montgomery, Lowndes, Macon, Chambers and Lee Counties AL</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-65 from Clanton to Hope Hull, I-85 from Shorter to Cusseta, and US-280 at Smiths Station</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, north to south on I-65, then east on I-85 from Montgomery, then Smiths Station. All four Love’s pages say Store Open 24-hours (Truck Care is listed 24 hours at Hope Hull and 6 a.m. – 11 p.m. at Clanton and Shorter; none at Smiths Station); the TA, Petro and both Pilot Company pages say Open 24 Hours. ONE9 #1365 Cusseta is a dealer-run stop on Pilot’s network, not a company store. None publishes a CAT-staffing schedule. All four Love’s list an RV dump (Hope Hull and Smiths Station also list RV friendly parking); Pilot flags Flying J #604 RV-friendly; TA Montgomery and Petro Shorter list no RV dump. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Alabama commercial vehicle enforcement weigh stations and inspection pull-offs on I-65 and I-85 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Chilton, Autauga, Elmore, Montgomery, Lowndes, Macon, Lee or Chambers County with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at all nine stops. Love’s, Pilot and TA / Petro publish no other store on I-65 between Birmingham and Clanton or between Hope Hull and Evergreen, and none in Prattville, Auburn or Opelika proper. Independent truck stops publish no CAT Scale on a page of their own, so they are not listed. South on US-231 from Montgomery to the Wiregrass, see <a href="/ozark-dothan/">Ozark / Dothan</a>. South on I-65 through Evergreen to Mobile and I-10, see <a href="/mobile-theodore-robertsdale/">Mobile / Theodore / Robertsdale / Evergreen</a>. North on I-65 into Birmingham, and I-20 / I-59 west to Tuscaloosa, see <a href="/eutaw-tuscaloosa-birmingham/">Eutaw / Tuscaloosa / Birmingham</a>; I-65 north to Decatur, see <a href="/cullman-falkville-decatur/">Cullman / Falkville / Decatur / Tuscumbia</a>; I-20 east to Atlanta, see <a href="/moody-lincoln-heflin/">Moody / Lincoln / Heflin / Gadsden</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/al/clanton/loves-travel-stop-clanton-368">Love’s #368 Clanton</a> · <a href="https://www.ta-petro.com/location/al/ta-montgomery/">TA Montgomery #0539</a> · <a href="https://www.loves.com/locations/al/hope-hull/loves-travel-stop-hope-hull-718">Love’s #718 Hope Hull</a> · <a href="https://pilotcompany.com/locations/us/al/hope-hull/900-tyson-rd">Flying J #604 Hope Hull</a> · <a href="https://www.loves.com/locations/al/shorter/loves-travel-stop-shorter-577">Love’s #577 Shorter</a> · <a href="https://www.ta-petro.com/location/al/petro-shorter/">Petro Shorter #0505</a> · <a href="https://pilotcompany.com/locations/us/al/tuskegee/3680-al-81">Pilot #1436 Tuskegee</a> · <a href="https://pilotcompany.com/locations/us/al/cusseta/5495-co-rd-388">ONE9 #1365 Cusseta</a> · <a href="https://www.loves.com/locations/al/smiths-station/loves-travel-stop-smiths-station-774">Love’s #774 Smiths Station</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/ozark-dothan/">Ozark / Dothan / Wiregrass / US-231 public scales (AL)</a></li>
      <li><a href="/mobile-theodore-robertsdale/">Mobile / Satsuma / Theodore / Robertsdale / Evergreen / I-10 · I-65 public scales (AL)</a></li>
      <li><a href="/eutaw-tuscaloosa-birmingham/">Eutaw / Tuscaloosa / McCalla / Birmingham / I-20 · I-59 · I-65 public scales (AL)</a></li>
      <li><a href="/cullman-falkville-decatur/">Cullman / Falkville / Decatur / Tuscumbia / I-65 · US-72 public scales (AL)</a></li>
      <li><a href="/moody-lincoln-heflin/">Moody / Lincoln / Heflin / Gadsden / I-20 · I-59 public scales (AL)</a></li>
      <li><a href="/hamilton-winfield-jasper/">Hamilton / Winfield / Jasper / Quinton / I-22 public scales (AL)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def cullman_falkville_decatur_body():
    order_cat = [
        "petro-0485-hanceville-al",
        "pilot-1550-cullman-al",
        "loves-877-cullman-al",
        "loves-381-falkville-al",
        "pilot-441-decatur-al",
        "loves-580-tuscumbia-al",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Cullman, Morgan or Colbert County with an operator page we can cite. We are not inventing one from quarries, poultry and feed mills, scrap yards, or third-party trucker directories. All six stops below are CAT Scales at truck stops, verified on Love’s, Pilot Company’s and Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Hanceville · Cullman · Falkville · Decatur · Tuscumbia · I-65 · US-72 · Alabama · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Cullman, Falkville, Decatur and Tuscumbia, Alabama</h1>
    <p class="lede">Six CAT Scales verified on the operators’ <em>own</em> location pages in north Alabama: on I-65 between Birmingham and the Tennessee line, Petro #0485 at Exit 299 in the Dodge City area of Hanceville, Pilot #1550 at Exit 304 and Love’s #877 at Exit 305 in Cullman, Love’s #381 at Exit 322 in Falkville, and Pilot #441 at Exit 334 in Decatur; plus Love’s #580 on US-72A in Tuscumbia, in the Shoals. Useful for U-Haul and PPM moves toward Huntsville and Redstone Arsenal, boat trailers on Wheeler and Wilson Lakes, RVs on the I-65 run to Nashville, and horse trailers across the Tennessee Valley.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Cullman, Morgan and Colbert Counties AL</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-65 from Hanceville and Cullman to Decatur, and US-72A at Tuscumbia</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, south to north by I-65 exit, then Tuscumbia to the west. All three Love’s pages say Store Open 24-hours (Truck Care is listed 24 hours at Falkville and 6 a.m. – 11 p.m. at Tuscumbia), both Pilot pages say Open 24 Hours, and Petro’s Dodge City page also says Open 24 Hours. Pilot #441 Decatur’s page also says store enhancements are underway with some amenities temporarily unavailable — call before you go. None publishes a CAT-staffing schedule. All three Love’s list an RV dump (Cullman also lists RV hookup; Tuscumbia lists 36 RV spaces); Pilot flags both of its stores RV-friendly; Petro lists no RV dump. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Alabama commercial vehicle enforcement weigh stations and inspection pull-offs on I-65 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Cullman, Morgan, Limestone, Madison or Colbert County with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at all six stops. Love’s, Pilot and TA / Petro publish no store on I-65 north of Decatur to the Tennessee line (Athens / Ardmore), and none in Huntsville; Pilot’s Alabama directory does not list an Athens store, so we do not list one. Independent truck stops publish no CAT Scale on a page of their own, so they are not listed. South on I-65 into Birmingham, and I-20 / I-59 west to Tuscaloosa, see <a href="/eutaw-tuscaloosa-birmingham/">Eutaw / Tuscaloosa / Birmingham</a>; farther south on I-65 to Montgomery and I-85 east, see <a href="/clanton-montgomery-shorter/">Clanton / Hope Hull / Montgomery / Shorter</a>; I-22 toward Memphis, see <a href="/hamilton-winfield-jasper/">Hamilton / Winfield / Jasper / Quinton</a>; I-20 east to Atlanta, see <a href="/moody-lincoln-heflin/">Moody / Lincoln / Heflin / Gadsden</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.ta-petro.com/location/al/petro-dodge-city/">Petro #0485 Dodge City (Hanceville)</a> · <a href="https://pilotcompany.com/locations/us/al/cullman/1600-county-road-437">Pilot #1550 Cullman</a> · <a href="https://www.loves.com/locations/al/cullman/loves-travel-stop-cullman-877">Love’s #877 Cullman</a> · <a href="https://www.loves.com/locations/al/falkville/loves-travel-stop-falkville-381">Love’s #381 Falkville</a> · <a href="https://pilotcompany.com/locations/us/al/decatur/3240-point-mallard-parkway">Pilot #441 Decatur</a> · <a href="https://www.loves.com/locations/al/tuscumbia/loves-travel-stop-tuscumbia-580">Love’s #580 Tuscumbia</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/ozark-dothan/">Ozark / Dothan / Wiregrass / US-231 public scales (AL)</a></li>
      <li><a href="/mobile-theodore-robertsdale/">Mobile / Satsuma / Theodore / Robertsdale / Evergreen / I-10 · I-65 public scales (AL)</a></li>
      <li><a href="/clanton-montgomery-shorter/">Clanton / Hope Hull / Montgomery / Shorter / I-65 · I-85 public scales (AL)</a></li>
      <li><a href="/eutaw-tuscaloosa-birmingham/">Eutaw / Tuscaloosa / McCalla / Birmingham / I-20 · I-59 · I-65 public scales (AL)</a></li>
      <li><a href="/hamilton-winfield-jasper/">Hamilton / Winfield / Jasper / Quinton / I-22 public scales (AL)</a></li>
      <li><a href="/moody-lincoln-heflin/">Moody / Lincoln / Heflin / Gadsden / I-20 · I-59 public scales (AL)</a></li>
      <li><a href="/olive-branch-new-albany-tupelo/">Olive Branch / New Albany / Tupelo / US-78 · I-22 public scales (MS)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def moody_lincoln_heflin_body():
    order_cat = [
        "loves-530-moody-al",
        "pilot-497-lincoln-al",
        "ta-0532-lincoln-al",
        "loves-818-heflin-al",
        "petro-0352-gadsden-al",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in St. Clair, Talladega, Cleburne or Etowah County with an operator page we can cite. We are not inventing one from quarries, steel and pipe plants, scrap yards, or third-party trucker directories. All five stops below are CAT Scales at truck stops, verified on Love’s, Pilot Company’s and TA / Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Moody · Lincoln · Heflin · Gadsden · I-20 · I-59 · Alabama · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Moody, Lincoln, Heflin and Gadsden, Alabama</h1>
    <p class="lede">Five CAT Scales verified on the operators’ <em>own</em> location pages east and northeast of Birmingham: on I-20 toward Atlanta, Love’s #530 at Exit 147 in Moody, Pilot #497 at Exit 165 and TA #0532 at Exit 168 in Lincoln, and Love’s #818 at Exit 205 in Heflin, the last big stop before the Georgia line; plus Petro #0352 at I-59 Exit 181 in Gadsden. Useful for U-Haul and PPM moves on the Birmingham–Atlanta corridor, boat trailers on Logan Martin Lake, RVs headed to Talladega, and horse trailers between Birmingham and north Georgia.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · St. Clair, Talladega, Cleburne and Etowah Counties AL</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-20 from Moody to Heflin, and I-59 at Gadsden</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, west to east by I-20 exit, then Gadsden on I-59. Both Love’s pages say Store Open 24-hours (Truck Care at Moody is listed 6 a.m. – 11 p.m.; at Heflin it is listed 24 hours), Pilot #497’s page says Open 24 Hours, and TA Lincoln’s page says Open 24 Hours. Petro Gadsden’s page sells fuel 24/7 but gives no store-hours statement. None publishes a CAT-staffing schedule. Love’s #530 and #818 list an RV dump and RV friendly parking (Heflin also lists RV hookup and 7 back-in RV spaces); Petro Gadsden lists an RV dump; Pilot flags #497 RV-friendly. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Alabama commercial vehicle enforcement weigh stations and inspection pull-offs on I-20 and I-59 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in St. Clair, Talladega, Cleburne or Etowah County with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at all five stops, and Petro Gadsden’s store hours. Not listed: Pilot #1549 at I-20 Exit 168 in Lincoln (75750 AL-77) — its own page lists no CAT Scale, so use TA #0532 across the exit or Pilot #497 at Exit 165. Love’s, Pilot and TA / Petro publish no store between Lincoln and Heflin (Oxford / Anniston). Independent truck stops publish no CAT Scale on a page of their own, so they are not listed. West into Birmingham, Tuscaloosa and I-65, see <a href="/eutaw-tuscaloosa-birmingham/">Eutaw / Tuscaloosa / Birmingham</a>; northwest on I-22, see <a href="/hamilton-winfield-jasper/">Hamilton / Winfield / Jasper / Quinton</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/al/moody/loves-travel-stop-moody-530">Love’s #530 Moody</a> · <a href="https://pilotcompany.com/locations/us/al/lincoln/130-honda-dr">Pilot #497 Lincoln</a> · <a href="https://www.ta-petro.com/location/al/ta-lincoln/">TA Lincoln #0532</a> · <a href="https://www.loves.com/locations/al/heflin/loves-travel-stop-heflin-818">Love’s #818 Heflin</a> · <a href="https://www.ta-petro.com/location/al/petro-gadsden/">Petro Gadsden #0352</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/ozark-dothan/">Ozark / Dothan / Wiregrass / US-231 public scales (AL)</a></li>
      <li><a href="/mobile-theodore-robertsdale/">Mobile / Satsuma / Theodore / Robertsdale / Evergreen / I-10 · I-65 public scales (AL)</a></li>
      <li><a href="/clanton-montgomery-shorter/">Clanton / Hope Hull / Montgomery / Shorter / I-65 · I-85 public scales (AL)</a></li>
      <li><a href="/cullman-falkville-decatur/">Cullman / Falkville / Decatur / Tuscumbia / I-65 · US-72 public scales (AL)</a></li>
      <li><a href="/eutaw-tuscaloosa-birmingham/">Eutaw / Tuscaloosa / McCalla / Birmingham / I-20 · I-59 public scales (AL)</a></li>
      <li><a href="/hamilton-winfield-jasper/">Hamilton / Winfield / Jasper / Quinton / I-22 public scales (AL)</a></li>
      <li><a href="/meridian-toomsuba-sandersville/">Meridian / Toomsuba / Sandersville / I-20 · I-59 public scales (MS)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def hamilton_winfield_jasper_body():
    order_cat = [
        "loves-814-hamilton-al",
        "pilot-1452-winfield-al",
        "loves-466-jasper-al",
        "loves-1048-quinton-al",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Marion or Walker County with an operator page we can cite. We are not inventing one from coal yards, quarries, timber mills, scrap yards, or third-party trucker directories. All four stops below are CAT Scales at truck stops, verified on Love’s and Pilot Company’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Hamilton · Winfield · Jasper · Quinton · I-22 · Alabama · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Hamilton, Winfield and Jasper, Alabama</h1>
    <p class="lede">Four CAT Scales verified on the operators’ <em>own</em> location pages along I-22 across northwest Alabama, from the Mississippi line toward Birmingham: Love’s #814 at Exit 14 in Hamilton; Pilot #1452 at Exit 30 in Winfield; Love’s #466 at Exit 65 in Jasper; and Love’s #1048 at Exit 78 in Quinton, the last big stop before the Birmingham metro. Useful for U-Haul and PPM moves on the Memphis–Birmingham corridor, RVs and boat trailers headed for Smith Lake and the Bankhead National Forest, and horse trailers between Tupelo and Birmingham.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Marion and Walker Counties AL</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-22 from Hamilton to Quinton</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, west to east by I-22 exit. All three Love’s pages say Store Open 24-hours (Truck Care at Hamilton and Jasper is listed 6 a.m. – 11 p.m.), and Pilot #1452’s page says Open 24 Hours. None publishes a CAT-staffing schedule. Love’s #814 and #466 list an RV dump plus RV oil change and RV motorhome mechanical and tire services; Love’s #1048 lists an RV dump, RV hookup and 5 back-in RV spaces. Pilot does not flag #1452 RV-friendly. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Alabama commercial vehicle enforcement weigh stations and inspection pull-offs on I-22 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Marion or Walker County with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at all four stops. Pilot’s Alabama directory lists only the Winfield store on I-22, and TA / Petro publish no I-22 location in Alabama. Independent truck stops publish no CAT Scale on a page of their own, so they are not listed. West on I-22 into Mississippi, see <a href="/olive-branch-new-albany-tupelo/">Olive Branch / New Albany / Tupelo</a>; at Birmingham, I-20 / I-59 and I-65, see <a href="/eutaw-tuscaloosa-birmingham/">Eutaw / Tuscaloosa / Birmingham</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/al/hamilton/loves-travel-stop-hamilton-814">Love’s #814 Hamilton</a> · <a href="https://pilotcompany.com/locations/us/al/winfield/159-michael-spann-dr">Pilot #1452 Winfield</a> · <a href="https://www.loves.com/locations/al/jasper/loves-travel-stop-jasper-466">Love’s #466 Jasper</a> · <a href="https://www.loves.com/locations/al/quinton/loves-travel-stop-quinton-1048">Love’s #1048 Quinton</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/ozark-dothan/">Ozark / Dothan / Wiregrass / US-231 public scales (AL)</a></li>
      <li><a href="/mobile-theodore-robertsdale/">Mobile / Satsuma / Theodore / Robertsdale / Evergreen / I-10 · I-65 public scales (AL)</a></li>
      <li><a href="/clanton-montgomery-shorter/">Clanton / Hope Hull / Montgomery / Shorter / I-65 · I-85 public scales (AL)</a></li>
      <li><a href="/cullman-falkville-decatur/">Cullman / Falkville / Decatur / Tuscumbia / I-65 · US-72 public scales (AL)</a></li>
      <li><a href="/moody-lincoln-heflin/">Moody / Lincoln / Heflin / Gadsden / I-20 · I-59 public scales (AL)</a></li>
      <li><a href="/olive-branch-new-albany-tupelo/">Olive Branch / New Albany / Tupelo / US-78 · I-22 public scales (MS)</a></li>
      <li><a href="/eutaw-tuscaloosa-birmingham/">Eutaw / Tuscaloosa / McCalla / Birmingham / I-20 · I-59 public scales (AL)</a></li>
      <li><a href="/meridian-toomsuba-sandersville/">Meridian / Toomsuba / Sandersville / I-20 · I-59 public scales (MS)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def eutaw_tuscaloosa_birmingham_body():
    order_cat = [
        "loves-773-eutaw-al",
        "pilot-76-tuscaloosa-al",
        "one9-4555-cottondale-al",
        "ta-0016-tuscaloosa-al",
        "petro-0319-bucksville-al",
        "flying-j-601-mccalla-al",
        "ta-express-0947-birmingham-al",
        "pilot-602-birmingham-al",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Greene, Tuscaloosa or Jefferson County with an operator page we can cite. We are not inventing one from steel mills, coal yards, quarries, timber and paper mills, scrap yards, or third-party trucker directories. All eight stops below are CAT Scales at truck stops, verified on Love’s, Pilot Company and TA / Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Eutaw · Tuscaloosa · Cottondale · McCalla · Birmingham · I-20 · I-59 · I-65 · Alabama · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Tuscaloosa and Birmingham, Alabama</h1>
    <p class="lede">Eight CAT Scales verified on the operators’ <em>own</em> location pages along the shared I-20 / I-59 run across west Alabama, from the Mississippi line to Birmingham: Love’s #773 at Exit 40 in Eutaw; Pilot #76 at Exit 76 and ONE9 #4555 and TA #0016 at Exit 77 on the east side of Tuscaloosa; Petro #0319 at Exit 100 (Bucksville) and Flying J #601 at Exit 104 in McCalla; TA Express #0947 at Exit 123 in west Birmingham; and Pilot #602 just north of downtown on I-65 at Exit 264. Useful for U-Haul and PPM moves around the University of Alabama and the Birmingham metro, RVs and boat trailers headed for Lake Tuscaloosa, Tannehill and the Black Warrior, and horse trailers between Meridian and Atlanta.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Greene, Tuscaloosa and Jefferson Counties AL</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales from Eutaw to Birmingham</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, west to east by I-20 / I-59 exit, with Pilot #602 on I-65 last. Love’s #773 says Store Open 24-hours (Truck Care too), and the four Pilot Company pages (Pilot #76, ONE9 #4555, Flying J #601, Pilot #602) say Open 24 Hours. The three TA / Petro pages sell fuel 24/7 but publish no store-hours statement, so we leave their hours unknown. None publishes a CAT-staffing schedule. Love’s #773 lists an RV dump, RV hookup and RV motorhome mechanical and tire services; TA #0016 and Petro #0319 list an RV dump; Pilot’s data for Flying J #601 and Pilot #602 lists RV parking, RV fuel lanes and an RV dump station. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Alabama commercial vehicle enforcement weigh stations and inspection pull-offs on I-20 / I-59 and I-65 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Greene, Tuscaloosa or Jefferson County with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at all eight stops, and store hours at the three TA / Petro stops. Not listed: the Pilot Dealer store #1534 at Exit 17 in Livingston (its own page lists no CAT Scale); Love’s #227 McCalla, whose own page marks it as limited services (held, same rule as other limited-services Love’s); and the Love’s Speedco in Cottondale (truck service only, no CAT Scale listed). Independent truck stops publish no CAT Scale on a page of their own, so they are not listed. East on I-20 toward Atlanta, and northeast on I-59 to Gadsden, see <a href="/moody-lincoln-heflin/">Moody / Lincoln / Heflin / Gadsden</a>. South on I-65 to Montgomery and east on I-85 toward Auburn and Atlanta, see <a href="/clanton-montgomery-shorter/">Clanton / Hope Hull / Montgomery / Shorter</a>. North on I-65 toward Huntsville and Nashville, see <a href="/cullman-falkville-decatur/">Cullman / Falkville / Decatur / Tuscumbia</a>. Northwest on I-22 toward Memphis, see <a href="/hamilton-winfield-jasper/">Hamilton / Winfield / Jasper / Quinton</a>. West on I-20 / I-59 into Mississippi, see <a href="/meridian-toomsuba-sandersville/">Meridian / Toomsuba / Sandersville</a>; north Mississippi on US-78 / I-22, see <a href="/olive-branch-new-albany-tupelo/">Olive Branch / New Albany / Tupelo</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/al/eutaw/loves-travel-stop-eutaw-773">Love’s #773 Eutaw</a> · <a href="https://pilotcompany.com/locations/us/al/tuscaloosa/4416-skyland-blvd-e">Pilot #76 Tuscaloosa</a> · <a href="https://pilotcompany.com/locations/us/al/cottondale/3201-buttermilk-rd">ONE9 #4555 Cottondale</a> · <a href="https://www.ta-petro.com/location/al/ta-tuscaloosa/">TA Tuscaloosa #0016</a> · <a href="https://www.ta-petro.com/location/al/petro-bucksville/">Petro Bucksville #0319</a> · <a href="https://pilotcompany.com/locations/us/al/mccalla/6098-mcashan-dr">Flying J #601 McCalla</a> · <a href="https://www.ta-petro.com/location/al/ta-express-birmingham/">TA Express Birmingham #0947</a> · <a href="https://pilotcompany.com/locations/us/al/birmingham/224-daniel-payne-dr">Pilot #602 Birmingham</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/ozark-dothan/">Ozark / Dothan / Wiregrass / US-231 public scales (AL)</a></li>
      <li><a href="/mobile-theodore-robertsdale/">Mobile / Satsuma / Theodore / Robertsdale / Evergreen / I-10 · I-65 public scales (AL)</a></li>
      <li><a href="/clanton-montgomery-shorter/">Clanton / Hope Hull / Montgomery / Shorter / I-65 · I-85 public scales (AL)</a></li>
      <li><a href="/cullman-falkville-decatur/">Cullman / Falkville / Decatur / Tuscumbia / I-65 · US-72 public scales (AL)</a></li>
      <li><a href="/moody-lincoln-heflin/">Moody / Lincoln / Heflin / Gadsden / I-20 · I-59 public scales (AL)</a></li>
      <li><a href="/hamilton-winfield-jasper/">Hamilton / Winfield / Jasper / Quinton / I-22 public scales (AL)</a></li>
      <li><a href="/meridian-toomsuba-sandersville/">Meridian / Toomsuba / Sandersville / I-20 · I-59 public scales (MS)</a></li>
      <li><a href="/olive-branch-new-albany-tupelo/">Olive Branch / New Albany / Tupelo / US-78 · I-22 public scales (MS)</a></li>
      <li><a href="/vicksburg-jackson-canton/">Vicksburg / Jackson / Pearl / Flowood / Canton / I-20 · I-55 public scales (MS)</a></li>
      <li><a href="/gulfport-biloxi-moss-point/">Poplarville / Picayune / Gulfport / Biloxi / Moss Point / I-59 · I-10 public scales (MS)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def batesville_winona_indianola_body():
    order_cat = [
        "loves-388-batesville-ms",
        "pilot-261-winona-ms",
        "loves-559-indianola-ms",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Panola, Montgomery or Sunflower County with an operator page we can cite. We are not inventing one from cotton gins, grain elevators, catfish or timber plants, gravel pits, scrap yards, or third-party trucker directories. All three stops below are CAT Scales at truck stops, verified on Love’s and Pilot Company’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Batesville · Winona · Indianola · I-55 · US-82 · Mississippi · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Batesville, Winona and Indianola, Mississippi</h1>
    <p class="lede">Three CAT Scales verified on the operators’ <em>own</em> location pages in north-central Mississippi: Love’s #388 at I-55 Exit 246 in Batesville, about an hour south of Memphis; Pilot #261 at I-55 / US-82 Exit 185 in Winona, between Grenada and Durant; and Love’s #559 on US-82 at US-49W in Indianola, out in the Delta west of Winona. Useful for U-Haul and PPM moves between Memphis and Jackson, Ole Miss and Delta State move-ins, RVs and boat trailers headed for Sardis, Enid and Grenada lakes, and horse trailers on I-55 and US-82.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Panola, Montgomery and Sunflower Counties MS</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales from Batesville to Indianola</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, north to south on I-55, then west on US-82. Both Love’s pages say Store Open 24-hours (Truck Care 6 a.m. – 11 p.m.), and Pilot #261’s page says Open 24 Hours. None publishes a CAT-staffing schedule. Love’s #388 and #559 list RV friendly parking and RV motorhome mechanical and tire services, and #559 also lists an RV dump; Pilot flags #261 as RV-friendly. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Mississippi commercial vehicle enforcement weigh stations and inspection pull-offs on I-55 and US-82 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Panola, Montgomery or Sunflower County with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at all three stops. Love’s, Pilot / Flying J and TA / Petro publish no other stores on I-55 between Canton and the Tennessee line — nothing of their own in Southaven, Hernando, Senatobia, Grenada or Durant — and independent truck stops publish no CAT Scale on a page of their own, so they are not listed. Love’s #889 at I-22 Exit 30 in Holly Springs lists CAT Scales but its own page says limited services, so it is held. The Golden Triangle (Love’s #677 West Point, Love’s #564 Columbus) is not on a page yet. North to Memphis and east on US-78 / I-22, see <a href="/olive-branch-new-albany-tupelo/">Olive Branch / New Albany / Tupelo</a>; south on I-55 to Canton and Jackson, see <a href="/vicksburg-jackson-canton/">Vicksburg / Jackson / Pearl / Canton</a>; west across the river, see <a href="/monroe-rayville-tallulah/">West Monroe / Monroe / Rayville / Tallulah</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/ms/batesville/loves-travel-stop-batesville-388">Love’s #388 Batesville</a> · <a href="https://pilotcompany.com/locations/us/ms/winona/403-sw-frontage-rd">Pilot #261 Winona</a> · <a href="https://www.loves.com/locations/ms/indianola/loves-travel-stop-indianola-559">Love’s #559 Indianola</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/olive-branch-new-albany-tupelo/">Olive Branch / New Albany / Tupelo / US-78 · I-22 public scales (MS)</a></li>
      <li><a href="/vicksburg-jackson-canton/">Vicksburg / Jackson / Pearl / Flowood / Canton / I-20 · I-55 public scales (MS)</a></li>
      <li><a href="/meridian-toomsuba-sandersville/">Meridian / Toomsuba / Sandersville / I-20 · I-59 public scales (MS)</a></li>
      <li><a href="/monroe-rayville-tallulah/">West Monroe / Monroe / Rayville / Tallulah / I-20 public scales (LA)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def olive_branch_new_albany_tupelo_body():
    order_cat = [
        "flying-j-677-olive-branch-ms",
        "pilot-174-new-albany-ms",
        "loves-398-tupelo-ms",
        "ta-express-0926-mooreville-ms",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in DeSoto, Union or Lee County with an operator page we can cite. We are not inventing one from gravel pits, timber and wood yards, poultry or furniture plants, scrap yards, or third-party trucker directories. All four stops below are CAT Scales at truck stops, verified on Pilot Company, Love’s and TA’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Olive Branch · New Albany · Tupelo · Mooreville · US-78 · I-22 · Mississippi · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Tupelo and Olive Branch, Mississippi</h1>
    <p class="lede">Four CAT Scales verified on the operators’ <em>own</em> location pages in north Mississippi, along the US-78 / I-22 route from the Memphis suburbs to Tupelo and on toward Birmingham: Flying J #677 at US-78 Exit 6 in Olive Branch; Pilot #174 at I-22 Exit 64 in New Albany; Love’s #398 at I-22 Exit 81 in Tupelo; and TA Express #0926 at I-22 Exit 94 in Mooreville, east of Tupelo. Useful for U-Haul and PPM moves around Memphis, Tupelo and Columbus AFB, RVs and boat trailers headed for the Tennessee–Tombigbee lakes, and horse trailers on I-22.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · DeSoto, Union and Lee Counties MS</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales from Olive Branch to Mooreville</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, west to east. Flying J #677 and Pilot #174 pages say Open 24 Hours, and Love’s #398 says Store Open 24-hours (Truck Care also 24 hours). TA Express Mooreville’s page publishes restaurant hours only — no store or scale hours — so call ahead. None publishes a CAT-staffing schedule. Pilot flags Flying J #677 and Pilot #174 as RV-friendly, and #677 lists an RV dump station and RV fuel lanes; Love’s #398 lists RV friendly parking and RV motorhome mechanical and tire services. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Mississippi commercial vehicle enforcement weigh stations and inspection pull-offs on US-78 / I-22 and I-55 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in DeSoto, Union or Lee County with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at all four stops, and TA Express Mooreville’s store hours. Love’s #889 at I-22 Exit 30 in Holly Springs lists CAT Scales, but its own page says the location has limited services, so it is held off this page for now. Pilot’s Mississippi directory lists one store each in Olive Branch and New Albany, and TA / Petro’s only north-Mississippi page is TA Express Mooreville. Independent truck stops publish no CAT Scale on a page of their own, so they are not listed. US-72 (Love’s #799 Walnut) and the Golden Triangle (Love’s #677 West Point, Love’s #564 Columbus) are not on a page yet. South toward Jackson, see <a href="/vicksburg-jackson-canton/">Vicksburg / Jackson / Pearl / Canton</a>; east Mississippi on I-20 / I-59, see <a href="/meridian-toomsuba-sandersville/">Meridian / Toomsuba / Sandersville</a>. South on I-55 toward Grenada and Winona, see <a href="/batesville-winona-indianola/">Batesville / Winona / Indianola</a>. East on I-22 into Alabama, see <a href="/hamilton-winfield-jasper/">Hamilton / Winfield / Jasper / Quinton</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://pilotcompany.com/locations/us/ms/olive-branch/4740-bethel-rd">Flying J #677 Olive Branch</a> · <a href="https://pilotcompany.com/locations/us/ms/new-albany/500-ms-15">Pilot #174 New Albany</a> · <a href="https://www.loves.com/locations/ms/tupelo/loves-travel-stop-tupelo-398">Love’s #398 Tupelo</a> · <a href="https://www.ta-petro.com/location/ms/ta-express-mooreville/">TA Express Mooreville #0926</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/hamilton-winfield-jasper/">Hamilton / Winfield / Jasper / Quinton / I-22 public scales (AL)</a></li>
      <li><a href="/batesville-winona-indianola/">Batesville / Winona / Indianola / I-55 · US-82 public scales (MS)</a></li>
      <li><a href="/meridian-toomsuba-sandersville/">Meridian / Toomsuba / Sandersville / I-20 · I-59 public scales (MS)</a></li>
      <li><a href="/vicksburg-jackson-canton/">Vicksburg / Jackson / Pearl / Flowood / Canton / I-20 · I-55 public scales (MS)</a></li>
      <li><a href="/gulfport-biloxi-moss-point/">Poplarville / Picayune / Gulfport / Biloxi / Moss Point / I-59 · I-10 public scales (MS)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def meridian_toomsuba_sandersville_body():
    order_cat = [
        "loves-848-sandersville-ms",
        "mr-fuel-1203-meridian-ms",
        "pilot-388-meridian-ms",
        "ta-0047-meridian-ms",
        "loves-343-toomsuba-ms",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Lauderdale or Jones County with an operator page we can cite. We are not inventing one from gravel pits, timber and wood yards, poultry plants, scrap yards, or third-party trucker directories. All five stops below are CAT Scales at truck stops, verified on Love’s, Pilot Company and TA’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Meridian · Toomsuba · Sandersville · Laurel · I-20 · I-59 · Mississippi · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Meridian, Mississippi</h1>
    <p class="lede">Five CAT Scales verified on the operators’ <em>own</em> location pages in east Mississippi, where I-59 from Hattiesburg and Laurel joins I-20 from Jackson for the run to Alabama: Love’s #848 at I-59 Exit 104 in Sandersville, north of Laurel; then on I-20 through Meridian, Mr. Fuel Travel Center #1203 at Exit 129, Pilot #388 at Exit 151 and TA #0047 at Exit 160; and Love’s #343 at Exit 165 in Toomsuba, the last of them before the Alabama line. Useful for U-Haul and PPM moves around NAS Meridian, RVs and boat trailers between Jackson and Birmingham or New Orleans, and horse trailers on I-20 and I-59.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Lauderdale and Jones Counties MS</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales from Sandersville to Toomsuba</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page — Sandersville on I-59 first, then the I-20 stops west to east through Meridian to Toomsuba. Every page says the store is open 24 hours (Love’s: Store Open 24-hours; Pilot and TA: Open 24 Hours). None publishes a CAT-staffing schedule. Love’s #848 lists RV friendly parking, RV oil change and RV motorhome mechanical and tire services; Love’s #343 lists RV motorhome mechanical and tire services; Pilot flags Pilot #388 as RV-friendly and does not flag Mr. Fuel #1203. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Mississippi commercial vehicle enforcement weigh stations and inspection pull-offs on I-20 and I-59 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Lauderdale or Jones County with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at all five stops. Pilot’s Mississippi directory lists two stores in Meridian (Mr. Fuel #1203 and Pilot #388), and TA / Petro’s only east-Mississippi page is TA Meridian. Independent truck stops publish no CAT Scale on a page of their own, so they are not listed. Hattiesburg (Love’s #565, which its own page marks as limited services), Magee on US-49 (Love’s #699), Lucedale on US-98 (Love’s #864) and McComb on I-55 (Love’s #393; TA McComb lists no CAT Scale) are not on a page yet. North Mississippi on US-78 / I-22, see <a href="/olive-branch-new-albany-tupelo/">Olive Branch / New Albany / Tupelo</a>. West on I-20, see <a href="/vicksburg-jackson-canton/">Vicksburg / Jackson / Pearl / Canton</a>; south on I-59 to the coast, see <a href="/gulfport-biloxi-moss-point/">Poplarville / Picayune / Gulfport / Biloxi / Moss Point</a>. East on I-20 / I-59 into Alabama, see <a href="/eutaw-tuscaloosa-birmingham/">Eutaw / Tuscaloosa / Birmingham</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/ms/sandersville/loves-travel-stop-sandersville-848">Love’s #848 Sandersville</a> · <a href="https://pilotcompany.com/locations/us/ms/meridian/10580-old-hwy-80-w">Mr. Fuel #1203 Meridian</a> · <a href="https://pilotcompany.com/locations/us/ms/meridian/1555-tommy-webb-dr">Pilot #388 Meridian</a> · <a href="https://www.ta-petro.com/location/ms/ta-meridian/">TA Meridian #0047</a> · <a href="https://www.loves.com/locations/ms/toomsuba/loves-travel-stop-toomsuba-343">Love’s #343 Toomsuba</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/eutaw-tuscaloosa-birmingham/">Eutaw / Tuscaloosa / McCalla / Birmingham / I-20 · I-59 public scales (AL)</a></li>
      <li><a href="/olive-branch-new-albany-tupelo/">Olive Branch / New Albany / Tupelo / US-78 · I-22 public scales (MS)</a></li>
      <li><a href="/vicksburg-jackson-canton/">Vicksburg / Jackson / Pearl / Flowood / Canton / I-20 · I-55 public scales (MS)</a></li>
      <li><a href="/gulfport-biloxi-moss-point/">Poplarville / Picayune / Gulfport / Biloxi / Moss Point / I-59 · I-10 public scales (MS)</a></li>
      <li><a href="/baton-rouge-hammond-slidell/">Port Allen / Baton Rouge / Hammond / Slidell / I-10 · I-12 public scales (LA)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def vicksburg_jackson_canton_body():
    order_cat = [
        "loves-776-vicksburg-ms",
        "petro-0506-jackson-ms",
        "pilot-77-jackson-ms",
        "flying-j-678-pearl-ms",
        "loves-420-flowood-ms",
        "loves-208-canton-ms",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Warren, Hinds, Rankin or Madison County with an operator page we can cite. We are not inventing one from gravel pits, ready-mix plants, scrap yards, cotton gins, grain elevators, or third-party trucker directories. All six stops below are CAT Scales at truck stops, verified on Love’s, Pilot and Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Vicksburg · Jackson · Pearl · Flowood · Canton · I-20 · I-55 · Mississippi · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Jackson and Vicksburg, Mississippi</h1>
    <p class="lede">Six CAT Scales verified on the operators’ <em>own</em> location pages in central Mississippi: Love’s #776 at I-20 Exit 15 east of Vicksburg, the first Love’s past the river bridge from Tallulah; then around Jackson, Petro #0506 on the I-20 W Frontage Road, Pilot #77 at I-55/20 Exit 45, Flying J #678 in Pearl and Love’s #420 in Flowood (both at Exit 47); and Love’s #208 at I-55 Exit 119 in Canton. Useful for U-Haul and PPM moves around Jackson State, Vicksburg’s river traffic, RVs headed to the Natchez Trace and Ross Barnett Reservoir, and horse trailers on I-20 and I-55.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Warren, Hinds, Rankin and Madison Counties MS</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales from Vicksburg to Canton</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page — Vicksburg first, then Jackson-area stops west to east, then Canton to the north. Every page says the store is open 24 hours (Love’s: Store Open 24-hours; Pilot and Petro: Open 24 Hours). None publishes a CAT-staffing schedule. Love’s #776, #420 and #208 list an RV dump; Love’s #776 and #208 also list RV motorhome mechanical and tire services; Pilot flags Flying J #678 Pearl as RV-friendly and does not flag Pilot #77 Jackson. Petro Jackson’s page lists no exit number. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Mississippi commercial vehicle enforcement weigh stations and inspection pull-offs on I-20 and I-55 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Warren, Hinds, Rankin or Madison County with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at all six stops. Petro Jackson’s exit number. Pilot’s Mississippi directory lists only one store each in Jackson and Pearl, and TA / Petro’s Mississippi pages are Petro Jackson, TA McComb, TA Meridian and TA Express Mooreville; we have not checked whether Love’s has other Jackson-area stores beyond #420, #208 and #776. Independent truck stops publish no CAT Scale on a page of their own, so they are not listed. East on I-20 to Meridian and Toomsuba, see <a href="/meridian-toomsuba-sandersville/">Meridian / Toomsuba / Sandersville</a>. McComb on I-55 and Hattiesburg on US-49 are not on a page yet. North on I-55 to Winona and Batesville, see <a href="/batesville-winona-indianola/">Batesville / Winona / Indianola</a>. North Mississippi on US-78 / I-22, see <a href="/olive-branch-new-albany-tupelo/">Olive Branch / New Albany / Tupelo</a>. West into Louisiana, see <a href="/monroe-rayville-tallulah/">West Monroe / Monroe / Rayville / Tallulah</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/ms/vicksburg/loves-travel-stop-vicksburg-776">Love’s #776 Vicksburg</a> · <a href="https://www.ta-petro.com/location/ms/petro-jackson/">Petro Jackson #0506</a> · <a href="https://pilotcompany.com/locations/us/ms/jackson/2520-s-gallatin-st">Pilot #77 Jackson</a> · <a href="https://pilotcompany.com/locations/us/ms/pearl/685-us-80">Flying J #678 Pearl</a> · <a href="https://www.loves.com/locations/ms/flowood/loves-travel-stop-flowood-420">Love’s #420 Flowood</a> · <a href="https://www.loves.com/locations/ms/canton/loves-travel-stop-canton-208">Love’s #208 Canton</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/batesville-winona-indianola/">Batesville / Winona / Indianola / I-55 · US-82 public scales (MS)</a></li>
      <li><a href="/olive-branch-new-albany-tupelo/">Olive Branch / New Albany / Tupelo / US-78 · I-22 public scales (MS)</a></li>
      <li><a href="/meridian-toomsuba-sandersville/">Meridian / Toomsuba / Sandersville / I-20 · I-59 public scales (MS)</a></li>
      <li><a href="/gulfport-biloxi-moss-point/">Poplarville / Picayune / Gulfport / Biloxi / Moss Point / I-59 · I-10 public scales (MS)</a></li>
      <li><a href="/monroe-rayville-tallulah/">West Monroe / Monroe / Rayville / Tallulah / I-20 public scales (LA)</a></li>
      <li><a href="/baton-rouge-hammond-slidell/">Port Allen / Baton Rouge / Hammond / Slidell / I-10 · I-12 public scales (LA)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def gulfport_biloxi_moss_point_body():
    order_cat = [
        "loves-619-poplarville-ms",
        "loves-860-picayune-ms",
        "loves-595-gulfport-ms",
        "flying-j-676-gulfport-ms",
        "loves-402-biloxi-ms",
        "pilot-586-moss-point-ms",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house on the Mississippi Gulf Coast or in Pearl River County with an operator page we can cite. We are not inventing one from shipyards, port terminals, scrap yards, timber and paper mills, gravel pits, or third-party trucker directories. All six stops below are CAT Scales at truck stops, verified on Love’s and Pilot’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Poplarville · Picayune · Gulfport · Biloxi · Moss Point · I-59 · I-10 · Mississippi · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Gulfport, Biloxi and Moss Point</h1>
    <p class="lede">Six CAT Scales verified on the operators’ <em>own</em> location pages in south Mississippi: Love’s #619 at I-59 Exit 29 in Poplarville and Love’s #860 at I-59 Exit 1 in Picayune; then along I-10 on the Gulf Coast, Love’s #595 at Exit 28 and Flying J #676 at Exit 31 in Gulfport, Love’s #402 at Exit 44 north of Biloxi, and Pilot #586 at Exit 69 in Moss Point near the Alabama line. Useful for U-Haul and PPM moves around Keesler AFB, the Seabee base in Gulfport and Naval Station Pascagoula, RVs and boat trailers headed to the coast, and horse trailers coming down I-59 from Hattiesburg.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Pearl River, Harrison and Jackson Counties MS</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales from Poplarville to Moss Point</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page — I-59 north to south, then I-10 west to east. All four Love’s pages say the store is open 24 hours, and both Pilot / Flying J pages say Open 24 Hours. None publishes a CAT-staffing schedule. Love’s #595 Gulfport lists an RV dump, RV hookups and an RV fuel lane; Love’s #619 Poplarville lists an RV dump; Love’s #860 Picayune lists RV parking; Pilot flags Flying J #676 Gulfport and Pilot #586 Moss Point as RV-friendly. Love’s #402 Biloxi lists no RV amenities. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Mississippi commercial vehicle enforcement weigh stations and inspection pull-offs on I-10 and I-59 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Pearl River, Hancock, Harrison or Jackson County with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at all six stops. Hancock County (Bay St. Louis, Waveland, Diamondhead) and Pascagoula / Ocean Springs: Pilot’s Mississippi directory lists no Pilot, Flying J or ONE9 store there, Love’s has no store there, and TA / Petro has no Gulf Coast page (TA’s Mississippi pages are Jackson, McComb, Meridian and Mooreville). Hattiesburg and Lucedale Love’s stores are not on a page yet; north on I-59 past Laurel, see <a href="/meridian-toomsuba-sandersville/">Meridian / Toomsuba / Sandersville</a>. Independent truck stops and casino truck plazas are not listed because they publish no CAT Scale on a page of their own. North on I-59 and I-20 east of Jackson, see <a href="/vicksburg-jackson-canton/">Vicksburg / Jackson / Pearl / Canton</a>. East on I-10 into Alabama (Grand Bay, Theodore, Mobile, Robertsdale), see <a href="/mobile-theodore-robertsdale/">Mobile / Theodore / Robertsdale / Evergreen</a>. West into Louisiana, see <a href="/baton-rouge-hammond-slidell/">Pearl River / Slidell / Mandeville / Hammond</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/ms/poplarville/loves-travel-stop-poplarville-619">Love’s #619 Poplarville</a> · <a href="https://www.loves.com/locations/ms/picayune/loves-travel-stop-picayune-860">Love’s #860 Picayune</a> · <a href="https://www.loves.com/locations/ms/gulfport/loves-travel-stop-gulfport-595">Love’s #595 Gulfport</a> · <a href="https://pilotcompany.com/locations/us/ms/gulfport/9351-canal-rd">Flying J #676 Gulfport</a> · <a href="https://www.loves.com/locations/ms/biloxi/loves-travel-stop-biloxi-402">Love’s #402 Biloxi</a> · <a href="https://pilotcompany.com/locations/us/ms/moss-point/6705-ms-63">Pilot #586 Moss Point</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/mobile-theodore-robertsdale/">Mobile / Satsuma / Theodore / Robertsdale / Evergreen / I-10 · I-65 public scales (AL)</a></li>
      <li><a href="/meridian-toomsuba-sandersville/">Meridian / Toomsuba / Sandersville / I-20 · I-59 public scales (MS)</a></li>
      <li><a href="/vicksburg-jackson-canton/">Vicksburg / Jackson / Pearl / Flowood / Canton / I-20 · I-55 public scales (MS)</a></li>
      <li><a href="/baton-rouge-hammond-slidell/">Port Allen / Baton Rouge / Hammond / Slidell / I-10 · I-12 public scales (LA)</a></li>
      <li><a href="/boyce-opelousas-lafayette/">Boyce / Bunkie / Opelousas / Lafayette / I-49 · I-10 public scales (LA)</a></li>
      <li><a href="/monroe-rayville-tallulah/">West Monroe / Monroe / Rayville / Tallulah / I-20 public scales (LA)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def baton_rouge_hammond_slidell_body():
    order_cat = [
        "loves-240-port-allen-la",
        "pilot-1439-port-allen-la",
        "one9-79-denham-springs-la",
        "pilot-300-hammond-la",
        "petro-0310-hammond-la",
        "pilot-1336-kentwood-la",
        "ta-express-0479-laplace-la",
        "loves-856-mandeville-la",
        "ta-0180-slidell-la",
        "pilot-1347-pearl-river-la",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in the Baton Rouge, Florida Parishes or North Shore area with an operator page we can cite. We are not inventing one from refineries, chemical plants, port and barge terminals, sugar mills, grain elevators, scrap yards, or third-party trucker directories. All ten stops below are CAT Scales at truck stops, verified on Love’s, Pilot’s and TA / Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Port Allen · Baton Rouge · Denham Springs · Hammond · LaPlace · Mandeville · Slidell · I-10 · I-12 · I-55 · I-59 · Louisiana · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Baton Rouge, Hammond and Slidell</h1>
    <p class="lede">Ten CAT Scales verified on the operators’ <em>own</em> location pages across southeast Louisiana: a pair at I-10 Exit 151 in Port Allen on Baton Rouge’s west bank (Love’s #240 and Pilot #1439); ONE9 #79 at I-12 Exit 10 in Denham Springs; a pair at the I-12 / I-55 crossroads in Hammond (Pilot #300 and Petro #0310), plus Pilot Dealer #1336 up I-55 in Kentwood; TA Express #0479 in LaPlace between Baton Rouge and New Orleans; Love’s #856 on I-12 at Mandeville; TA #0180 at I-10 Exit 266 in Slidell; and Pilot Dealer #1347 on I-59 at Pearl River. Useful for U-Haul and PPM moves around Baton Rouge, LSU, Southeastern and the North Shore, RVs and boat trailers on I-10 and I-12, and horse trailers headed to and from Mississippi.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · West Baton Rouge, Livingston, Tangipahoa, St. John the Baptist and St. Tammany Parishes LA</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales from Port Allen to Slidell</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, roughly west to east. Both Love’s pages, all four Pilot / ONE9 pages and TA Express Laplace say the store is open 24 hours; Petro Hammond and TA Slidell sell fuel 24/7 but give no store-hours statement. None publishes a CAT-staffing schedule. Pilot flags Hammond #300 and ONE9 Denham Springs as RV-friendly; both Love’s pages list an RV dump, Love’s #240 lists RV-friendly parking and Love’s #856 lists RV hookups. Pilot Dealer stores at Kentwood and Pearl River are dealer-operated. TA’s Laplace page gives no exit number. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Louisiana commercial vehicle enforcement weigh stations and inspection pull-offs on I-10, I-12, I-55 and I-59 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in these parishes with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at all ten stops. Store hours at Petro Hammond and TA Slidell. Baton Rouge proper (east bank), Gonzales and Sorrento: Pilot’s Louisiana directory lists no Pilot, Flying J or ONE9 store there, Love’s has no store there, and TA / Petro has no page there. TA Express St. Rose #0480 (I-310 Exit 2) lists no CAT Scale on its own page, so it is left off. Love’s Hammond #923 is a Speedco truck-service shop, not a travel stop. New Orleans proper: no chain CAT stop we can cite. Independent truck stops and casino truck plazas are not listed because they publish no CAT Scale on a page of their own. West on I-10, see <a href="/boyce-opelousas-lafayette/">Breaux Bridge / Lafayette / Duson</a> and <a href="/lake-charles-vinton-egan/">Egan / Lake Charles / Vinton</a>. East into Mississippi on I-10 and north on I-59, see <a href="/gulfport-biloxi-moss-point/">Picayune / Gulfport / Biloxi / Moss Point</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/la/port-allen/loves-travel-stop-port-allen-240">Love’s #240 Port Allen</a> · <a href="https://pilotcompany.com/locations/us/la/port-allen/420-n-lobdell-hwy">Pilot #1439 Port Allen</a> · <a href="https://pilotcompany.com/locations/us/la/denham-springs/2601-s-range-ave">ONE9 #79 Denham Springs</a> · <a href="https://pilotcompany.com/locations/us/la/hammond/2111-sw-railroad-ave">Pilot #300 Hammond</a> · <a href="https://www.ta-petro.com/location/la/petro-hammond/">Petro Hammond #0310</a> · <a href="https://pilotcompany.com/locations/us/la/kentwood/802-ave-g">Pilot Dealer #1336 Kentwood</a> · <a href="https://www.ta-petro.com/location/la/ta-express-laplace/">TA Express Laplace #0479</a> · <a href="https://www.loves.com/locations/la/mandeville/loves-travel-stop-mandeville-856">Love’s #856 Mandeville</a> · <a href="https://www.ta-petro.com/location/la/ta-slidell/">TA Slidell #0180</a> · <a href="https://pilotcompany.com/locations/us/la/pearl-river/65583-pump-slough-rd">Pilot Dealer #1347 Pearl River</a> · no CAT: <a href="https://www.ta-petro.com/location/la/ta-express-st-rose/">TA Express St. Rose #0480</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/gulfport-biloxi-moss-point/">Poplarville / Picayune / Gulfport / Biloxi / Moss Point / I-59 · I-10 public scales (MS)</a></li>
      <li><a href="/boyce-opelousas-lafayette/">Boyce / Bunkie / Opelousas / Lafayette / I-49 · I-10 public scales (LA)</a></li>
      <li><a href="/lake-charles-vinton-egan/">Vinton / Lake Charles / Iowa / Egan / I-10 public scales (LA)</a></li>
      <li><a href="/shreveport-bossier-minden/">Shreveport / Bossier / Minden / I-20 · I-49 public scales (LA)</a></li>
      <li><a href="/monroe-rayville-tallulah/">West Monroe / Monroe / Rayville / Tallulah / I-20 public scales (LA)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def lake_charles_vinton_egan_body():
    order_cat = [
        "loves-362-vinton-la",
        "loves-243-lake-charles-la",
        "pilot-1051-iowa-la",
        "petro-0534-egan-la",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Calcasieu, Jefferson Davis or Acadia Parish with an operator page we can cite. We are not inventing one from refineries, port terminals, rice mills, grain elevators, scrap yards, or third-party trucker directories. All four stops below are CAT Scales at truck stops, verified on Love’s, Pilot’s and Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Vinton · Lake Charles · Iowa · Egan · I-10 · Louisiana · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Lake Charles, Vinton and southwest Louisiana</h1>
    <p class="lede">Four CAT Scales verified on the operators’ <em>own</em> location pages along I-10 in southwest Louisiana: Love’s #362 in Vinton (Exit 7), the first CAT stop after the Texas line; a side-by-side pair at the Iowa exit east of Lake Charles (Exit 43) — Love’s #243 and Pilot #1051; and Petro #0534 in Egan (Exit 76) between Jennings and Crowley. Useful for U-Haul and PPM moves around Lake Charles and McNeese, RVs and boat trailers on I-10 between Houston and Lafayette, and horse or stock trailers headed across the Sabine.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Calcasieu and Acadia Parishes LA</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-10 from Vinton to Egan</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, west to east on I-10. Both Love’s pages, Pilot #1051 and Petro Egan all say the store is open 24 hours. None publishes a CAT-staffing schedule. Love’s #243 says it has limited services (Truck Care limited to weekday mornings) — the CAT Scale is still listed, but call if you are arriving late or on a weekend. Pilot flags #1051 as RV-friendly; both Love’s pages list an RV dump, and Love’s #362 lists RV-friendly parking. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Louisiana commercial vehicle enforcement weigh stations and inspection pull-offs on I-10 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Calcasieu, Jefferson Davis or Acadia Parish with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at all four stops. Lake Charles city, Sulphur and Westlake: Pilot’s directory lists no Pilot, Flying J or ONE9 store there, Love’s has no store there, and TA / Petro has no page there — so there is no chain CAT stop we can cite inside Lake Charles itself. The ONE9 Dealer on the South Frontage Road at Welsh (I-10 Exit 48 per Pilot) lists no CAT Scale on its own page, so it is left off. Pilot’s directory shows no store in Jennings or Crowley. Independent truck stops and casino truck plazas are not listed because they publish no CAT Scale on a page of their own. East on I-10, see <a href="/boyce-opelousas-lafayette/">Duson / Lafayette / Breaux Bridge</a>, then <a href="/baton-rouge-hammond-slidell/">Port Allen / Baton Rouge / Hammond / Slidell</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/la/vinton/loves-travel-stop-vinton-362">Love’s #362 Vinton</a> · <a href="https://www.loves.com/locations/la/lake-charles/loves-travel-stop-lake-charles-243">Love’s #243 Lake Charles</a> · <a href="https://pilotcompany.com/locations/us/la/iowa/1119-lowe-grout-rd">Pilot #1051 Iowa</a> · <a href="https://www.ta-petro.com/location/la/petro-egan/">Petro Egan #0534</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/baton-rouge-hammond-slidell/">Port Allen / Baton Rouge / Hammond / Slidell / I-10 · I-12 public scales (LA)</a></li>
      <li><a href="/boyce-opelousas-lafayette/">Boyce / Bunkie / Opelousas / Lafayette / I-49 · I-10 public scales (LA)</a></li>
      <li><a href="/shreveport-bossier-minden/">Shreveport / Bossier / Minden / I-20 · I-49 public scales (LA)</a></li>
      <li><a href="/monroe-rayville-tallulah/">West Monroe / Monroe / Rayville / Tallulah / I-20 public scales (LA)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def boyce_opelousas_lafayette_body():
    order_cat = [
        "loves-720-boyce-la",
        "pilot-1105-bunkie-la",
        "loves-875-opelousas-la",
        "loves-663-port-barre-la",
        "pilot-274-breaux-bridge-la",
        "loves-523-duson-la",
        "ta-0161-lafayette-la",
        "loves-897-new-iberia-la",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Rapides, St. Landry, St. Martin, Acadia, Lafayette or Iberia Parish with an operator page we can cite. We are not inventing one from sugar mills, grain elevators, cotton gins, timber or scrap yards, or third-party trucker directories. All eight stops below are CAT Scales at truck stops, verified on Pilot’s, Love’s and TA’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Boyce · Bunkie · Opelousas · Lafayette · I-49 · I-10 · Louisiana · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Opelousas, Lafayette and central Louisiana</h1>
    <p class="lede">Eight CAT Scales verified on the operators’ <em>own</em> location pages in central and Acadiana Louisiana: down I-49 from Love’s #720 in Boyce (Exit 94) and Pilot #1105 in Bunkie (Exit 40) to Love’s #875 in Opelousas (Exit 15), plus Love’s #663 in Port Barre on US-190, then along I-10 at Pilot #274 in Breaux Bridge (Exit 109), Love’s #523 in Duson (Exit 92) and TA #0161 in north Lafayette, and Love’s #897 in New Iberia on US-90. Useful for U-Haul and PPM moves around Lafayette, RVs and boat trailers heading to the Gulf coast or Texas, and horse or stock trailers on I-49 and I-10.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Rapides, St. Landry, St. Martin, Acadia, Lafayette and Iberia Parishes LA</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-49 and I-10 around Lafayette</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, north to south on I-49, then I-10 and US-90. Both Pilot pages and all five Love’s pages say the store is open 24 hours; TA Lafayette publishes no store-hours statement. None publishes a CAT-staffing schedule. Pilot flags #1105 as RV-friendly; the Boyce, Opelousas and Duson Love’s pages list an RV dump and RV-friendly parking, and New Iberia lists an RV dump and RV hookups. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Louisiana commercial vehicle enforcement weigh stations and inspection pull-offs on I-49 and I-10 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in these parishes with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at all eight stops. TA Lafayette store hours. Alexandria and Pineville: the Pilot store on North MacArthur Drive (I-49 Exit 86) and Love’s #392 in Pineville could not be confirmed on an operator page tonight, so they are left off. West on I-10 toward Lake Charles and Texas, see <a href="/lake-charles-vinton-egan/">Egan / Iowa / Lake Charles / Vinton</a>. East on I-10 and I-12 toward Baton Rouge, Hammond and Slidell, see <a href="/baton-rouge-hammond-slidell/">Port Allen / Denham Springs / Hammond / Mandeville / Slidell</a>. Independent truck stops are not listed because they publish no CAT Scale on a page of their own. North on I-49, see <a href="/shreveport-bossier-minden/">Greenwood / Shreveport / Haughton / Minden</a>. Northeast Louisiana, see <a href="/monroe-rayville-tallulah/">West Monroe / Monroe / Rayville / Tallulah</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/la/boyce/loves-travel-stop-boyce-720">Love’s #720 Boyce</a> · <a href="https://pilotcompany.com/locations/us/la/bunkie/7349-la-29">Pilot #1105 Bunkie</a> · <a href="https://www.loves.com/locations/la/opelousas/loves-travel-stop-opelousas-875">Love’s #875 Opelousas</a> · <a href="https://www.loves.com/locations/la/port-barre/loves-travel-stop-port-barre-663">Love’s #663 Port Barre</a> · <a href="https://pilotcompany.com/locations/us/la/breaux-bridge/2112-rees-st">Pilot #274 Breaux Bridge</a> · <a href="https://www.loves.com/locations/la/duson/loves-travel-stop-duson-523">Love’s #523 Duson</a> · <a href="https://www.ta-petro.com/location/la/ta-lafayette/">TA Lafayette #0161</a> · <a href="https://www.loves.com/locations/la/new-iberia/loves-travel-stop-new-iberia-897">Love’s #897 New Iberia</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/baton-rouge-hammond-slidell/">Port Allen / Baton Rouge / Hammond / Slidell / I-10 · I-12 public scales (LA)</a></li>
      <li><a href="/lake-charles-vinton-egan/">Vinton / Lake Charles / Iowa / Egan / I-10 public scales (LA)</a></li>
      <li><a href="/shreveport-bossier-minden/">Shreveport / Bossier / Minden / I-20 · I-49 public scales (LA)</a></li>
      <li><a href="/monroe-rayville-tallulah/">West Monroe / Monroe / Rayville / Tallulah / I-20 public scales (LA)</a></li>
      <li><a href="/tyler-winona/">Lindale / Tyler / Winona / I-20 public scales (TX)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def monroe_rayville_tallulah_body():
    order_cat = [
        "pilot-428-west-monroe-la",
        "loves-806-monroe-la",
        "pilot-335-rayville-la",
        "loves-237-tallulah-la",
        "ta-0046-tallulah-la",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Ouachita, Richland or Madison Parish with an operator page we can cite. We are not inventing one from gravel pits, grain elevators, cotton gins, timber or scrap yards, or third-party trucker directories. All five stops below are CAT Scales at truck stops, verified on Pilot’s, Love’s and TA’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">West Monroe · Monroe · Rayville · Tallulah · I-20 · Louisiana · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near West Monroe, Monroe and Tallulah, Louisiana</h1>
    <p class="lede">Five CAT Scales verified on the operators’ <em>own</em> location pages along I-20 in northeast Louisiana: Pilot #428 in West Monroe (Exit 112), Love’s #806 in east Monroe (Exit 124), Pilot #335 in Rayville (Exit 138), and a pair at Tallulah Exit 171 — Love’s #237 and TA #0046 — the last CAT stops before the Mississippi River bridge to Vicksburg (continue east on <a href="/vicksburg-jackson-canton/">Vicksburg / Jackson / Canton</a>). Useful for U-Haul and PPM moves around Monroe and the University of Louisiana Monroe, RVs and boat trailers on I-20 between Shreveport and Jackson, and horse or livestock trailers headed to the Delta.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Ouachita, Richland and Madison Parishes LA</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-20 from West Monroe to Tallulah</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, west to east on I-20. Both Pilot pages and both Love’s pages say the store is open 24 hours; TA Tallulah publishes fuel 24/7 but no store-hours statement. None publishes a CAT-staffing schedule. Pilot flags #428 and #335 as RV-friendly; both Love’s pages list an RV dump, and Love’s #237 lists RV-friendly parking. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Louisiana commercial vehicle enforcement weigh stations and inspection pull-offs on I-20 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Ouachita, Richland or Madison Parish with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at all five stops. TA Tallulah store hours. Ruston and Lincoln Parish: Pilot’s directory lists no Pilot, Flying J or ONE9 store in Ruston, Arcadia, Calhoun or Delhi, Love’s has no store between Minden and Monroe, and TA has no Ruston, Monroe or West Monroe page — so there is no CAT stop we can cite on I-20 between Minden (Exit 49) and West Monroe (Exit 112). Independent truck stops are not listed because they publish no CAT Scale on a page of their own. West on I-20, see <a href="/shreveport-bossier-minden/">Greenwood / Shreveport / Haughton / Minden</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://pilotcompany.com/locations/us/la/west-monroe/300-well-rd">Pilot #428 West Monroe</a> · <a href="https://www.loves.com/locations/la/monroe/loves-travel-stop-monroe-806">Love’s #806 Monroe</a> · <a href="https://pilotcompany.com/locations/us/la/rayville/103-grimshaw-st">Pilot #335 Rayville</a> · <a href="https://www.loves.com/locations/la/tallulah/loves-travel-stop-tallulah-237">Love’s #237 Tallulah</a> · <a href="https://www.ta-petro.com/location/la/ta-tallulah/">TA Tallulah #0046</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/vicksburg-jackson-canton/">Vicksburg / Jackson / Pearl / Flowood / Canton / I-20 · I-55 public scales (MS)</a></li>
      <li><a href="/boyce-opelousas-lafayette/">Boyce / Bunkie / Opelousas / Lafayette / I-49 · I-10 public scales (LA)</a></li>
      <li><a href="/shreveport-bossier-minden/">Shreveport / Bossier / Minden / I-20 · I-49 public scales (LA)</a></li>
      <li><a href="/tyler-winona/">Lindale / Tyler / Winona / I-20 public scales (TX)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def shreveport_bossier_minden_body():
    order_cat = [
        "loves-209-greenwood-la",
        "flyingj-665-greenwood-la",
        "ta-0237-greenwood-la",
        "petro-0308-shreveport-la",
        "loves-854-shreveport-la",
        "pilot-199-haughton-la",
        "loves-289-minden-la",
        "loves-858-mansfield-la",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Caddo, Bossier or Webster Parish with an operator page we can cite. We are not inventing one from gravel yards, grain elevators, timber or scrap yards, or third-party trucker directories. All eight stops below are CAT Scales at truck stops, verified on Pilot’s, Love’s and TA / Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Greenwood · Shreveport · Haughton · Minden · I-20 · I-49 · Louisiana · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales near Shreveport, Bossier City and Minden, Louisiana</h1>
    <p class="lede">Eight CAT Scales verified on the operators’ <em>own</em> location pages around Shreveport: four on I-20 at the Texas line in Greenwood and west Shreveport (Love’s #209 and Flying J #665 at Exit 3, TA #0237 at Exit 5, Petro #0308 at Exit 8), Love’s #854 on I-49 in north Shreveport (Exit 215), Pilot #199 in Haughton east of Bossier City (I-20 Exit 33), Love’s #289 in Minden (I-20 Exit 49) and Love’s #858 in Mansfield on I-49 south (Exit 172). Useful for U-Haul and PPM moves around Shreveport–Bossier and Barksdale AFB, RVs on I-20 between Dallas and Monroe, and horse and stock trailers.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Caddo, Bossier, Webster and De Soto Parishes LA</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales around Shreveport and Bossier City</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, west to east on I-20, then I-49 south. Pilot, Flying J, TA Greenwood and all four Love’s pages say the store is open 24 hours; Petro Shreveport publishes fuel 24/7 but no store-hours statement. None publishes a CAT-staffing schedule. Pilot flags #665 and #199 as RV-friendly; all four Love’s pages and TA Greenwood list an RV dump, and Love’s #854 and #289 list RV-friendly parking. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Louisiana commercial vehicle enforcement weigh stations and inspection pull-offs on I-20 and I-49 are for commercial vehicles — not a place to buy a civilian weight ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Caddo, Bossier or Webster Parish with an operator page that sells walk-up weight certificates. CAT-scale staffing hours at all eight stops. Petro Shreveport store hours. Pilot’s directory lists no Pilot, Flying J or ONE9 store in Shreveport, Bossier City or Minden itself. Independent truck stops are not listed because they publish no CAT Scale on a page of their own. West on I-20 into Texas, see <a href="/tyler-winona/">Lindale / Tyler / Winona</a>. East on I-20, see <a href="/monroe-rayville-tallulah/">West Monroe / Monroe / Rayville / Tallulah</a>. South on I-49 from Mansfield, see <a href="/boyce-opelousas-lafayette/">Boyce / Bunkie / Opelousas / Lafayette</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/la/greenwood/loves-travel-stop-greenwood-209">Love’s #209 Greenwood</a> · <a href="https://pilotcompany.com/locations/us/la/greenwood/9510-greenwood-rd">Flying J #665 Greenwood</a> · <a href="https://www.ta-petro.com/location/la/ta-greenwood/">TA Greenwood #0237</a> · <a href="https://www.ta-petro.com/location/la/petro-shreveport/">Petro Shreveport #0308</a> · <a href="https://www.loves.com/locations/la/shreveport/loves-travel-stop-shreveport-854">Love’s #854 Shreveport</a> · <a href="https://pilotcompany.com/locations/us/la/haughton/490-n-elm-st">Pilot #199 Haughton</a> · <a href="https://www.loves.com/locations/la/minden/loves-travel-stop-minden-289">Love’s #289 Minden</a> · <a href="https://www.loves.com/locations/la/mansfield/loves-travel-stop-mansfield-858">Love’s #858 Mansfield</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/boyce-opelousas-lafayette/">Boyce / Bunkie / Opelousas / Lafayette / I-49 · I-10 public scales (LA)</a></li>
      <li><a href="/monroe-rayville-tallulah/">West Monroe / Monroe / Rayville / Tallulah / I-20 public scales (LA)</a></li>
      <li><a href="/tyler-winona/">Lindale / Tyler / Winona / I-20 public scales (TX)</a></li>
      <li><a href="/sulphur-springs-texarkana/">Caddo Mills / Sulphur Springs / Texarkana / I-30 public scales (TX)</a></li>
      <li><a href="/rockwall-terrell-van/">Rockwall / Terrell / Canton / Van / I-30 · I-20 public scales (TX)</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def tyler_winona_body():
    order_cat = [
        "pilot-486-tyler-tx",
        "one9-1295-tyler-tx",
        "loves-815-winona-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Smith or Gregg County with an operator page we can cite. We are not inventing one from gravel yards, feed mills, poultry plants, scrap yards, or third-party trucker directories. All three stops below are CAT Scales at truck stops, verified on Pilot’s and Love’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Lindale · Tyler · Winona · I-20 · Smith County TX · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-20 near Lindale, Tyler and Winona, Texas</h1>
    <p class="lede">Three CAT Scales verified on the operators’ <em>own</em> location pages along I-20 north of Tyler, west to east: Pilot #486 at FM 14 between Lindale and Tyler (Exit 562), ONE9 Dealer #1295 at US-271 (Exit 571A) and Love’s #815 at Barber Rd in Winona (Exit 575). Useful for U-Haul and PPM moves in and out of Tyler, RVs and fifth-wheels on I-20 between Dallas and Shreveport, and horse and stock trailers.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Smith County TX</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-20 near Tyler</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, west to east. Both Pilot pages say open 24 hours, and Love’s says the store is open 24 hours. None publishes a CAT-staffing schedule. Pilot flags #486 and #1295 as RV-friendly; Love’s #815 lists an RV dump, RV-friendly parking and RV hookups. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle enforcement sites and roadside inspection pull-offs on I-20 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Smith or Gregg County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all three stops. Not listed because their own pages name no CAT Scale: TA Express Kilgore #0281 (I-20 Exit 587, 4403 TX-42) and ONE9 Dealer #1512 Longview (3302 S Eastman Rd, I-20 at Eastman). Love’s all-locations list has no Lindale, Tyler, Kilgore, Longview or Marshall store. Independent stops in Lindale and Tyler are not listed because they publish no CAT Scale on a page of their own. West on I-20, see <a href="/rockwall-terrell-van/">Rockwall / Terrell / Canton / Van</a>. East on I-20 into Louisiana, see <a href="/shreveport-bossier-minden/">Greenwood / Shreveport / Haughton / Minden</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://pilotcompany.com/locations/us/tx/tyler/12881-fm-14">Pilot #486 Tyler</a> · <a href="https://pilotcompany.com/locations/us/tx/tyler/16243-us-271">ONE9 Dealer #1295 Tyler</a> · <a href="https://www.loves.com/locations/tx/winona/loves-travel-stop-winona-815">Love’s #815 Winona</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/shreveport-bossier-minden/">Shreveport / Bossier / Minden / I-20 · I-49 public scales (LA)</a></li>
      <li><a href="/rockwall-terrell-van/">Rockwall / Terrell / Canton / Van / I-30 · I-20 public scales</a></li>
      <li><a href="/sulphur-springs-texarkana/">Caddo Mills / Sulphur Springs / Texarkana / I-30 public scales</a></li>
      <li><a href="/corsicana-buffalo-huntsville/">Corsicana / Fairfield / Buffalo / Huntsville / I-45 public scales</a></li>
      <li><a href="/south-dallas-ellis-county/">South Dallas / Red Oak / Italy / I-35E · I-45 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def rockwall_terrell_van_body():
    order_cat = [
        "ta-0049-rockwall-tx",
        "loves-283-rockwall-tx",
        "ta-0233-terrell-tx",
        "pilot-883-canton-tx",
        "loves-287-van-tx",
        "loves-651-van-tx",
        "pilot-1287-van-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Rockwall, Kaufman or Van Zandt County with an operator page we can cite. We are not inventing one from aggregate yards, feed mills, scrap yards, or third-party trucker directories. All seven stops below are CAT Scales at truck stops, verified on TA’s, Love’s and Pilot’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Rockwall · Terrell · Canton · Van · I-30 · I-20 · Rockwall, Kaufman and Van Zandt Counties TX · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales east of Dallas: Rockwall, Terrell, Canton and Van, Texas</h1>
    <p class="lede">Seven CAT Scales verified on the operators’ <em>own</em> location pages: TA #0049 (I-30 Exit 68) and Love’s #283 (I-30 Exit 70) in Rockwall, TA #0233 in Terrell (I-20 Exit 503), Pilot #883 near Canton (I-20 Exit 533), and Love’s #287, Love’s #651 and Pilot #1287 together at Van (I-20 Exit 540). Useful for U-Haul and PPM moves leaving Dallas eastbound, RVs and fifth-wheels heading for Tyler, Shreveport or Texarkana, and horse and stock trailers going to Canton.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Rockwall, Kaufman and Van Zandt Counties TX</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales east of Dallas on I-30 and I-20</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, I-30 first, then I-20 west to east. Every Love’s page says the store is open 24 hours, and both Pilot pages say open 24 hours. The two TA pages say fuel is available 24/7 but publish no store-hours statement. None publishes a CAT-staffing schedule. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle enforcement sites and roadside inspection pull-offs on I-30 and I-20 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Rockwall, Kaufman or Van Zandt County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all seven stops. TA Rockwall and TA Terrell store hours. Not listed because their own Pilot pages name no CAT Scale: ONE9 Dealer #1282 Terrell (I-20, 1100 FM 148) and ONE9 Dealer #1379 Greenville (I-30). Mesquite, Forney, Royse City and Wills Point: no Pilot, Love’s or TA store pages found. East on I-30 past Greenville, see <a href="/sulphur-springs-texarkana/">Caddo Mills / Sulphur Springs / Texarkana</a>. East on I-20 past Van, see <a href="/tyler-winona/">Lindale / Tyler / Winona</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.ta-petro.com/location/tx/ta-rockwall/">TA Rockwall #0049</a> · <a href="https://www.loves.com/locations/tx/rockwall/loves-travel-stop-rockwall-283">Love’s #283 Rockwall</a> · <a href="https://www.ta-petro.com/location/tx/ta-terrell/">TA Terrell #0233</a> · <a href="https://pilotcompany.com/locations/us/tx/canton/9800-i-20-frontage-rd">Pilot #883 Canton</a> · <a href="https://www.loves.com/locations/tx/van/loves-travel-stop-van-287">Love’s #287 Van</a> · <a href="https://www.loves.com/locations/tx/van/loves-travel-stop-van-651">Love’s #651 Van</a> · <a href="https://pilotcompany.com/locations/us/tx/van/133-fm-314">Pilot #1287 Van</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/tyler-winona/">Lindale / Tyler / Winona / I-20 public scales</a></li>
      <li><a href="/sulphur-springs-texarkana/">Caddo Mills / Sulphur Springs / Texarkana / I-30 public scales</a></li>
      <li><a href="/south-dallas-ellis-county/">South Dallas / Red Oak / Italy / I-35E · I-45 public scales</a></li>
      <li><a href="/fort-worth-denton/">Fort Worth / Denton / I-35W public scales</a></li>
      <li><a href="/weatherford-fort-worth/">Weatherford / Fort Worth west / I-20 public scales</a></li>
      <li><a href="/hillsboro-waco/">Hillsboro / Waco / Troy / I-35 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def south_dallas_ellis_body():
    order_cat = [
        "loves-294-dallas-tx",
        "pilot-433-dallas-tx",
        "pilot-726-dallas-tx",
        "ta-0150-dallas-south-tx",
        "loves-331-hutchins-tx",
        "pilot-1290-red-oak-tx",
        "loves-216-midlothian-tx",
        "loves-721-alma-tx",
        "loves-628-italy-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in south Dallas or Ellis County with an operator page we can cite. We are not inventing one from aggregate yards, cement plants, scrap yards, or third-party trucker directories. All nine stops below are CAT Scales at truck stops, verified on Love’s, Pilot’s and TA’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">South Dallas · Hutchins · Red Oak · Midlothian · Ennis · Italy · I-20 · I-35E · I-45 · US-287 · Dallas and Ellis Counties TX · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in south Dallas and Ellis County, Texas</h1>
    <p class="lede">Nine CAT Scales verified on the operators’ <em>own</em> location pages: Love’s #294 (I-20 Exit 466), Pilot #433 (Exit 470), Pilot #726 and TA #0150 (both Exit 472, near I-635) along I-20 in south Dallas, Love’s #331 in Hutchins (I-45 Exit 272), Pilot #1290 in Red Oak (I-35E Exit 410), Love’s #216 in Midlothian (US-287 at US-67), Love’s #721 south of Ennis (I-45 Exit 246), and Love’s #628 in Italy (I-35E Exit 386). Useful for U-Haul and PPM moves in and out of Dallas, RVs and fifth-wheels heading for Houston or Austin, and horse and stock trailers.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Dallas and Ellis Counties TX</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales in south Dallas and Ellis County</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, I-20 first, then south. Every Love’s page says the store is open 24 hours; all three Pilot pages say open 24 hours. TA #0150’s page says fuel is available 24/7 and truck service runs around the clock, but it publishes no store-hours statement. Pilot #433 also says “store enhancements underway – some amenities temporarily unavailable,” so call before you drive there for the scale. None publishes a CAT-staffing schedule. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle enforcement sites and roadside inspection pull-offs on I-20, I-35E, I-45 and US-287 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Dallas or Ellis County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all nine stops. TA Dallas South store hours. Whether the scale at Pilot #433 is affected by its remodel. Not listed because their own Pilot pages name no CAT Scale: Pilot Dealer #1297 Italy (I-35E Exit 386), ONE9 Dealer #1320 Waxahachie (US-287 & FM 664), ONE9 Dealer #1300 Ennis (US-287 & TX-34), ONE9 Dealer #1248 Wilmer (I-45) and ONE9 Dealer #1416 Dallas (I-20, Mountain Creek Pkwy). East of Dallas on I-30 and I-20 is on <a href="/rockwall-terrell-van/">Rockwall / Terrell / Canton / Van</a>; I-45 south of Ennis continues on <a href="/corsicana-buffalo-huntsville/">Corsicana / Fairfield / Buffalo / Huntsville</a>; north Dallas is not listed yet. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/tx/dallas/loves-travel-stop-dallas-294">Love’s #294 Dallas</a> · <a href="https://pilotcompany.com/locations/us/tx/dallas/8787-s-lancaster-rd">Pilot #433 Dallas</a> · <a href="https://pilotcompany.com/locations/us/tx/dallas/7425-bonnie-view-rd">Pilot #726 Dallas</a> · <a href="https://www.ta-petro.com/location/tx/ta-dallas-south/">TA Dallas South #0150</a> · <a href="https://www.loves.com/locations/tx/hutchins/loves-travel-stop-hutchins-331">Love’s #331 Hutchins</a> · <a href="https://pilotcompany.com/locations/us/tx/red-oak/200-s-i-35-service-rd">Pilot #1290 Red Oak</a> · <a href="https://www.loves.com/locations/tx/midlothian/loves-travel-stop-midlothian-216">Love’s #216 Midlothian</a> · <a href="https://www.loves.com/locations/tx/alma/loves-travel-stop-alma-721">Love’s #721 Alma</a> · <a href="https://www.loves.com/locations/tx/italy/loves-travel-stop-italy-628">Love’s #628 Italy</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/corsicana-buffalo-huntsville/">Corsicana / Fairfield / Buffalo / Huntsville / I-45 public scales</a></li>
      <li><a href="/rockwall-terrell-van/">Rockwall / Terrell / Canton / Van / I-30 · I-20 public scales</a></li>
      <li><a href="/hillsboro-waco/">Hillsboro / Waco / Troy / I-35 public scales</a></li>
      <li><a href="/fort-worth-denton/">Fort Worth / Denton / I-35W public scales</a></li>
      <li><a href="/weatherford-fort-worth/">Weatherford / Fort Worth west / I-20 public scales</a></li>
      <li><a href="/decatur-rhome-bridgeport/">Decatur / Rhome / Bridgeport / US-287 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def temple_belton_jarrell_body():
    order_cat = [
        "loves-719-troy-tx",
        "ta-express-0449-belton-tx",
        "flying-j-507-jarrell-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house here yet</h2>
    <p>We have not found a walk-up public scale house in Bell or Williamson County with an operator page we can cite. We are not inventing one from aggregate yards, feed mills, scrap yards, or third-party trucker directories. All three stops below are CAT Scales at truck stops, verified on Love’s, TA’s and Pilot’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Troy · Temple · Belton · Jarrell · I-35 · Bell and Williamson Counties TX · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-35 around Temple, Belton and Jarrell, Texas</h1>
    <p class="lede">Three CAT Scales verified on the operators’ <em>own</em> location pages along I-35 between Waco and Georgetown, north to south: Love’s #719 in Troy (Exit 308 northbound / 306 southbound, north of Temple), TA Express #0449 in Belton (Exit 289) and Flying J #507 in Jarrell (Exit 275). Useful for U-Haul and PPM moves in and out of Fort Cavazos / Killeen, Temple and Belton, RVs and fifth-wheels running I-35 to Austin, and horse and stock trailers.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Bell and Williamson Counties TX</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-35 from Troy to Jarrell</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, north to south. Love’s #719 says the store is open 24 hours, and the Flying J Jarrell page says open 24 hours. The TA Express Belton page says fuel is available 24/7 but publishes no store-hours statement. None publishes a CAT-staffing schedule. Love’s #719 Troy also appears on <a href="/hillsboro-waco/">Hillsboro / Waco / Troy</a>. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle enforcement sites and roadside inspection pull-offs on I-35 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Bell or Williamson County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all three stops. TA Express Belton store hours. ONE9 Dealer #1338 Jarrell (13745 N I-35) is not listed because its own Pilot page names no CAT Scale. A Love’s #251 Temple page address redirects to Love’s search page, so we could not verify it and do not list it. Pilot lists no stores in Temple, Belton, Salado, Killeen, Georgetown or Round Rock. North of Troy, I-35 continues on <a href="/hillsboro-waco/">Hillsboro / Waco / Troy</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/tx/troy/loves-travel-stop-troy-719">Love’s #719 Troy</a> · <a href="https://www.ta-petro.com/location/tx/ta-express-belton/">TA Express Belton #0449</a> · <a href="https://pilotcompany.com/locations/us/tx/jarrell/11710-n-i-35">Flying J #507 Jarrell</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/hillsboro-waco/">Hillsboro / Waco / Troy / I-35 public scales</a></li>
      <li><a href="/corsicana-buffalo-huntsville/">Corsicana / Fairfield / Buffalo / Huntsville / I-45 public scales</a></li>
      <li><a href="/south-dallas-ellis-county/">South Dallas / Red Oak / Italy / I-35E · I-45 public scales</a></li>
      <li><a href="/fort-worth-denton/">Fort Worth / Denton / I-35W public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def hillsboro_waco_body():
    order_cat = [
        "petro-0533-north-hillsboro-tx",
        "ta-0333-hillsboro-tx",
        "loves-231-hillsboro-tx",
        "pilot-739-waco-tx",
        "pilot-432-waco-tx",
        "loves-719-troy-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this stretch yet</h2>
    <p>We have not found a walk-up public scale house in Hill, McLennan or Bell County with an operator page we can cite. We are not inventing one from aggregate yards, grain elevators, scrap yards, or third-party trucker directories. All six stops below are CAT Scales at truck stops, verified on Petro’s, TA’s, Love’s and Pilot’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Hillsboro · Waco · Troy · I-35 · I-35E · Hill, McLennan and Bell Counties TX · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-35 from Hillsboro through Waco to Troy, Texas</h1>
    <p class="lede">Six CAT Scales verified on the operators’ <em>own</em> location pages along I-35 in Central Texas: Petro #0533 at Carl’s Corner (I-35E Exit 374), TA #0333 (Exit 370) and Love’s #231 (Exit 368A) in Hillsboro, Pilot #739 (Exit 331) and Pilot #432 (Exit 328) on the south side of Waco, and Love’s #719 in Troy (Exit 308 northbound / 306 southbound) between Waco and Temple. Useful for U-Haul and PPM moves between Dallas–Fort Worth and Austin (including Fort Cavazos households heading north), RVs and fifth-wheels, and horse and stock trailers.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Hill, McLennan and Bell Counties TX</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on I-35 from Hillsboro to Troy</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page, north to south. Petro North Hillsboro says it is open 24 hours; both Pilot pages say open 24 hours; both Love’s pages say the store is open 24 hours (Love’s #231 also flagged “limited services” and shorter Truck Care hours on 11 Nov — call ahead); TA Hillsboro lists a CAT Scale but publishes only restaurant and truck-service hours, with no 24-hour store statement. None publishes a CAT-staffing schedule. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle enforcement sites and roadside inspection pull-offs on I-35, I-35E and I-35W are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Hill, McLennan or Bell County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all six stops. TA Hillsboro store hours. ONE9 Dealer #1417 Lorena (I-35 Exit 323) is not listed because its own Pilot page names no CAT Scale. Love’s has announced a planned stop in West, TX — not open, not listed. Italy / I-35E north of Carl’s Corner is on <a href="/south-dallas-ellis-county/">South Dallas / Red Oak / Italy</a>; south of Troy, I-35 continues on <a href="/temple-belton-jarrell/">Temple / Belton / Jarrell</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.ta-petro.com/location/tx/petro-carls-corner/">Petro North Hillsboro #0533</a> · <a href="https://www.ta-petro.com/location/tx/ta-hillsboro/">TA Hillsboro #0333</a> · <a href="https://www.loves.com/locations/tx/hillsboro/loves-travel-stop-hillsboro-231">Love’s #231 Hillsboro</a> · <a href="https://pilotcompany.com/locations/us/tx/waco/2409-s-new-rd">Pilot #739 Waco</a> · <a href="https://pilotcompany.com/locations/us/tx/waco/8055-south-i-35">Pilot #432 Waco</a> · <a href="https://www.loves.com/locations/tx/troy/loves-travel-stop-troy-719">Love’s #719 Troy</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/temple-belton-jarrell/">Temple / Belton / Jarrell / I-35 public scales</a></li>
      <li><a href="/corsicana-buffalo-huntsville/">Corsicana / Fairfield / Buffalo / Huntsville / I-45 public scales</a></li>
      <li><a href="/south-dallas-ellis-county/">South Dallas / Red Oak / Italy / I-35E · I-45 public scales</a></li>
      <li><a href="/fort-worth-denton/">Fort Worth / Denton / I-35W public scales</a></li>
      <li><a href="/weatherford-fort-worth/">Weatherford / Fort Worth west / I-20 public scales</a></li>
      <li><a href="/decatur-rhome-bridgeport/">Decatur / Rhome / Bridgeport / US-287 public scales</a></li>
      <li><a href="/sweetwater-abilene-cisco/">Sweetwater / Abilene / Cisco / I-20 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def decatur_rhome_bridgeport_body():
    order_cat = [
        "loves-380-rhome-tx",
        "pilot-1140-rhome-tx",
        "ta-express-0456-decatur-tx",
        "loves-713-bridgeport-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Wise County yet</h2>
    <p>We have not found a walk-up public scale house in Decatur, Rhome or Bridgeport with an operator page we can cite. We are not inventing one from aggregate quarries, sand and gravel pits, feed mills, scrap yards, or third-party trucker directories. All four stops below are CAT Scales at truck stops, verified on Love’s, Pilot’s and TA’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Rhome · Decatur · Bridgeport · US-287 · US-380 · Wise County TX · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on US-287 from Rhome to Decatur, Texas, plus Bridgeport on US-380</h1>
    <p class="lede">Four CAT Scales verified on the operators’ <em>own</em> location pages in Wise County, the first stretch of US-287 north of Fort Worth: Love’s #380 and Pilot #1140 in Rhome, TA Express #0456 in Decatur, and Love’s #713 in Bridgeport on US-380. Useful for U-Haul and PPM moves out of north Fort Worth, RVs and fifth-wheels heading to Lake Bridgeport or up US-287 to the Panhandle, and horse and stock trailers.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Wise County TX</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales in Rhome, Decatur and Bridgeport</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Both Love’s pages list CAT Scales and say the store is open 24 hours; Pilot #1140 lists a CAT Scale and says it is open 24 hours; TA Express Decatur lists a CAT Scale but publishes only restaurant hours, with no 24-hour store statement. None publishes a CAT-staffing schedule. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle enforcement sites and roadside inspection pull-offs on US-287, US-81 and US-380 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Wise County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all four stops. TA Express Decatur store hours. ONE9 #1291 Bowie (US-287, Montague County) lists no CAT Scale on its own page. Pilot #434 at I-35W Exit 65 (Alliance, Fort Worth) is on the <a href="/fort-worth-denton/">Fort Worth / Denton I-35W page</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/tx/rhome/loves-travel-stop-rhome-380">Love’s #380 Rhome</a> · <a href="https://pilotcompany.com/locations/us/tx/rhome/8221-us-287">Pilot #1140 Rhome</a> · <a href="https://www.ta-petro.com/location/tx/ta-express-decatur/">TA Express Decatur #0456</a> · <a href="https://www.loves.com/locations/tx/bridgeport/loves-travel-stop-bridgeport-713">Love’s #713 Bridgeport</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/fort-worth-denton/">Fort Worth / Denton / I-35W public scales</a></li>
      <li><a href="/childress-wichita-falls/">Childress / Quanah / Vernon / Wichita Falls / US-287 public scales</a></li>
      <li><a href="/weatherford-fort-worth/">Weatherford / Fort Worth west / I-20 public scales</a></li>
      <li><a href="/amarillo/">Amarillo / I-40 public scales</a></li>
      <li><a href="/sweetwater-abilene-cisco/">Sweetwater / Abilene / Cisco / I-20 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)

def childress_wichita_falls_body():
    order_cat = [
        "pilot-1003-childress-tx",
        "loves-662-quanah-tx",
        "ta-0945-vernon-tx",
        "loves-269-wichita-falls-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on US-287 between Childress and Wichita Falls yet</h2>
    <p>We have not found a walk-up public scale house in Childress, Hardeman, Wilbarger or Wichita County with an operator page we can cite. We are not inventing one from grain elevators, cotton gins, feedyards, aggregate plants, scrap yards, or third-party trucker directories. All four stops below are CAT Scales at truck stops, verified on Pilot’s, Love’s and TA’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Childress · Quanah · Vernon · Wichita Falls · US-287 · Childress, Hardeman, Wilbarger and Wichita Counties TX · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on US-287 from Childress to Wichita Falls, Texas</h1>
    <p class="lede">Four CAT Scales verified on the operators’ <em>own</em> location pages along US-287, the main road between Amarillo and Fort Worth: Pilot #1003 at Childress, Love’s #662 at Quanah, TA #0945 at Vernon, and Love’s #269 at Wichita Falls. Useful for U-Haul and PPM moves around Sheppard AFB, RVs and fifth-wheels cutting between the Panhandle and DFW, and horse and stock trailers.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Childress, Hardeman, Wilbarger and Wichita Counties TX</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales on US-287: Childress, Quanah, Vernon and Wichita Falls</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Pilot #1003 lists a CAT Scale and says it is open 24 hours; both Love’s pages list CAT Scales and say the store is open 24 hours; TA Vernon lists a CAT Scale and 24/7 fuel but publishes no 24-hour store statement. On 8 Nov 2026 Love’s Quanah page also flagged a city boil order with some services limited, so call ahead there. None publishes a CAT-staffing schedule. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle enforcement sites and roadside inspection pull-offs on US-287, US-281 and I-44 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in these four counties with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all four stops. TA Vernon store hours. Love’s #247 Memphis (US-287) does not list a CAT Scale on its own page. Electra and Henrietta are unchecked; ONE9 #1291 Bowie lists no CAT Scale. Decatur and Rhome toward Fort Worth are on <a href="/decatur-rhome-bridgeport/">their own page</a>. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://pilotcompany.com/locations/us/tx/childress/2301-avenue-f-nw">Pilot #1003 Childress</a> · <a href="https://www.loves.com/locations/tx/quanah/loves-travel-stop-quanah-662">Love’s #662 Quanah</a> · <a href="https://www.ta-petro.com/location/tx/ta-vernon-tx/">TA #0945 Vernon</a> · <a href="https://www.loves.com/locations/tx/wichita-falls/loves-travel-stop-wichita-falls-269">Love’s #269 Wichita Falls</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/decatur-rhome-bridgeport/">Decatur / Rhome / Bridgeport / US-287 public scales</a></li>
      <li><a href="/fort-worth-denton/">Fort Worth / Denton / I-35W public scales</a></li>
      <li><a href="/amarillo/">Amarillo / I-40 public scales</a></li>
      <li><a href="/vega-dumas-dalhart/">Vega / Dumas / Dalhart (Texas Panhandle) public scales</a></li>
      <li><a href="/weatherford-fort-worth/">Weatherford / Fort Worth west / I-20 public scales</a></li>
      <li><a href="/sweetwater-abilene-cisco/">Sweetwater / Abilene / Cisco / I-20 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)


def vega_dumas_dalhart_body():
    order_cat = [
        "pilot-1027-vega-tx",
        "loves-626-dumas-tx",
        "loves-836-dalhart-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Vega, Dumas or Dalhart yet</h2>
    <p>We have not found a walk-up public scale house in Oldham, Moore or Dallam County with an operator page we can cite. We are not inventing one from grain elevators, feedyards, cotton gins, aggregate plants, scrap yards, or third-party trucker directories. All three stops below are CAT Scales at truck stops, verified on Pilot Flying J’s and Love’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Vega · Dumas · Dalhart · I-40 · US-287 · US-87 · Oldham, Moore and Dallam Counties TX · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in the Texas Panhandle outside Amarillo: Vega, Dumas and Dalhart</h1>
    <p class="lede">Three CAT Scales verified on the operators’ <em>own</em> location pages around Amarillo: Pilot #1027 at Vega (I-40 Exit 36, about 30 miles west), Love’s #626 at Dumas (US-287, about 50 miles north), and Love’s #836 at Dalhart (US-87 north of town). Useful for U-Haul and PPM moves in the northern Panhandle, RVs and fifth-wheels heading to Colorado or New Mexico, and horse and stock trailers.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Oldham, Moore and Dallam Counties TX</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales in Vega, Dumas and Dalhart</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Pilot #1027 lists a CAT Scale and says it is open 24 hours; both Love’s pages list CAT Scales and say the store is open 24 hours. None publishes a CAT-staffing schedule. In Amarillo itself there are six more CAT stops on <a href="/amarillo/">the Amarillo page</a>. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle enforcement sites and roadside inspection pull-offs on I-40, US-287 and US-87 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Oldham, Moore or Dallam County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all three stops. Hereford, Canyon, Stratford, Channing and Shamrock are unchecked for own-page CAT. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://pilotcompany.com/locations/us/tx/vega/6555-us-385">Pilot #1027 Vega</a> · <a href="https://www.loves.com/locations/tx/dumas/loves-travel-stop-dumas-626">Love’s #626 Dumas</a> · <a href="https://www.loves.com/locations/tx/dalhart/loves-travel-stop-dalhart-836">Love’s #836 Dalhart</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/amarillo/">Amarillo / I-40 public scales</a></li>
      <li><a href="/childress-wichita-falls/">Childress / Quanah / Vernon / Wichita Falls / US-287 public scales</a></li>
      <li><a href="/tucumcari-glenrio/">Tucumcari / Glenrio / I-40 public scales</a></li>
      <li><a href="/clovis-hobbs-eunice/">Clovis / Hobbs / Eunice (eastern NM) public scales</a></li>
      <li><a href="/weatherford-fort-worth/">Weatherford / Fort Worth west / I-20 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)


def weatherford_fort_worth_body():
    order_cat = [
        "pilot-206-weatherford-tx",
        "petro-0302-weatherford-tx",
        "loves-273-weatherford-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Weatherford yet</h2>
    <p>We have not found a walk-up public scale house in Weatherford, Willow Park, Aledo or Brock with an operator page we can cite. We are not inventing one from cotton gins, aggregate plants, scrap yards, landfill gate scales, or third-party trucker directories. All three stops below are CAT Scales at truck stops, verified on Pilot Flying J’s, TA Petro’s and Love’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Weatherford · Fort Worth west · I-20 · Parker County TX · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on I-20 at Weatherford, west of Fort Worth</h1>
    <p class="lede">Three CAT Scales verified on the operators’ <em>own</em> location pages on I-20 at Weatherford, the west approach to Fort Worth: Pilot #206 (Exit 406), Petro #0302 (Exit 409 at Clear Lake Road), and Love’s #273 (Exit 410). Useful for U-Haul and PPM moves into Parker and Tarrant Counties, RVs and fifth-wheels on I-20, and horse and stock trailers.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Parker County TX</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales in Weatherford on I-20</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Pilot #206 and Love’s #273 each list a CAT Scale and say the store is open 24 hours; Petro Weatherford lists a CAT Scale and 24/7 fuel but no 24-hour store statement. None publishes a CAT-staffing schedule. West on I-20 toward Ranger and Abilene, see <a href="/sweetwater-abilene-cisco/">Sweetwater / Abilene / Cisco / Ranger</a>. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle enforcement sites and roadside inspection pull-offs on I-20 are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Parker or western Tarrant County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all three stops, and Petro Weatherford’s store hours. Eastland, Brock, Willow Park, Aledo and Fort Worth I-20 east of Exit 410 are unchecked for additional own-page CAT. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://pilotcompany.com/locations/us/tx/weatherford/1201-w-i-20">Pilot #206 Weatherford</a> · <a href="https://www.ta-petro.com/location/tx/petro-weatherford/">Petro Weatherford #0302</a> · <a href="https://www.loves.com/locations/tx/weatherford/loves-travel-stop-weatherford-273">Love’s #273 Weatherford</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/decatur-rhome-bridgeport/">Decatur / Rhome / Bridgeport / US-287 public scales</a></li>
      <li><a href="/fort-worth-denton/">Fort Worth / Denton / I-35W public scales</a></li>
      <li><a href="/sweetwater-abilene-cisco/">Sweetwater / Abilene / Cisco / Ranger / I-20 public scales</a></li>
      <li><a href="/odessa-midland-big-spring/">Monahans / Odessa / Midland / Big Spring / I-20 public scales</a></li>
      <li><a href="/van-horn-fort-stockton-pecos/">Van Horn / Fort Stockton / Pecos public scales</a></li>
      <li><a href="/amarillo/">Amarillo / I-40 public scales</a></li>
      <li><a href="/el-paso-santa-teresa/">El Paso / Anthony / Santa Teresa / I-10 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)


def amarillo_body():
    order_cat = [
        "loves-250-amarillo-tx",
        "loves-200-amarillo-tx",
        "ta-0055-amarillo-tx",
        "petro-0307-amarillo-tx",
        "pilot-436-amarillo-tx",
        "flyingj-723-amarillo-tx",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    cards_c = "\n".join(card(s) for s in cat)
    n = len(cat)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in Amarillo yet</h2>
    <p>We have not found a walk-up public scale house in Amarillo, Canyon or Bushland with an operator page we can cite. We are not inventing one from grain elevators, feedyards, aggregate plants, landfill gate scales, or third-party trucker directories. All six stops below are CAT Scales at truck stops, verified on Love’s, Pilot Flying J’s and TA Petro’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Amarillo · I-40 · Potter County TX · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales around Amarillo (I-40 Exits 60–76)</h1>
    <p class="lede">Six CAT Scales verified on the operators’ <em>own</em> location pages along I-40 through Amarillo: Love’s #250 at Exit 60 on the west side, then an east-side cluster of Love’s #200 and TA #0055 at Exit 74 (Whitaker Rd), Petro #0307 and Pilot #436 at Exit 75 (Lakeside Dr), and Flying J #723 at Exit 76. Useful for U-Haul and PPM moves, RVs and fifth-wheels crossing the Panhandle, and horse and livestock trailers in ranch country.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Potter County TX</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales around Amarillo</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. Both Love’s pages and both Pilot Flying J pages list a CAT Scale and say the store is open 24 hours; TA and Petro list a CAT Scale and 24/7 fuel but no 24-hour store statement. None publishes a CAT-staffing schedule. The east-side stops sit within about two miles of each other near the airport, so if one scale lane is busy, the next exit is close. Exit 60 is about 15 miles west. Love’s #261 on I-27 (Canyon Dr) and Love’s #229 at Exit 96 near Claude list no CAT Scale, so they are not here. West on I-40 into New Mexico, see <a href="/tucumcari-glenrio/">Tucumcari / Glenrio / I-40</a>. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>Texas DPS commercial vehicle enforcement sites and roadside inspection pull-offs are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Potter or Randall County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all six stops, and TA and Petro store hours. Canyon, Dumas, Hereford and Vega are unchecked. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/tx/amarillo/loves-travel-stop-amarillo-250">Love’s #250 Amarillo</a> · <a href="https://www.loves.com/locations/tx/amarillo/loves-travel-stop-amarillo-200">Love’s #200 Amarillo</a> · <a href="https://www.ta-petro.com/location/tx/ta-amarillo/">TA Amarillo #0055</a> · <a href="https://www.ta-petro.com/location/tx/petro-amarillo/">Petro Amarillo #0307</a> · <a href="https://pilotcompany.com/locations/us/tx/amarillo/715-s-lakeside-dr">Pilot #436 Amarillo</a> · <a href="https://pilotcompany.com/locations/us/tx/amarillo/9601-e-i-40">Flying J #723 Amarillo</a> · <a href="https://www.loves.com/locations/tx/amarillo/loves-travel-stop-amarillo-261">Love’s #261</a> and <a href="https://www.loves.com/locations/tx/claude/loves-travel-stop-claude-229">Love’s #229</a> (no CAT) · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/vega-dumas-dalhart/">Vega / Dumas / Dalhart (Texas Panhandle) public scales</a></li>
      <li><a href="/tucumcari-glenrio/">Tucumcari / Glenrio / I-40 public scales</a></li>
      <li><a href="/clovis-hobbs-eunice/">Clovis / Hobbs / Eunice (eastern NM) public scales</a></li>
      <li><a href="/el-paso-santa-teresa/">El Paso / Anthony / Santa Teresa / I-10 public scales</a></li>
      <li><a href="/van-horn-fort-stockton-pecos/">Van Horn / Fort Stockton / Pecos public scales</a></li>
      <li><a href="/odessa-midland-big-spring/">Monahans / Odessa / Midland / Big Spring / I-20 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cat)


def clovis_hobbs_eunice_body():
    order_cat = [
        "loves-329-clovis",
        "pilot-557-hobbs",
        "loves-760-eunice",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    che = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(che)
    dedicated_block = """
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house in eastern New Mexico yet</h2>
    <p>We have not found a walk-up public scale house in Clovis, Portales, Hobbs, Lovington or Eunice with an operator page we can cite. We are not inventing one from feed lots, dairies, oilfield yards, gravel pits, landfill gate scales, or third-party trucker directories. All three stops below are CAT Scales at truck stops, verified on Love’s and Pilot’s own location pages.</p>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Clovis · Hobbs · Eunice · Curry &amp; Lea Counties NM · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in eastern New Mexico (Clovis, Hobbs &amp; Eunice)</h1>
    <p class="lede">Three CAT Scales verified on the operators’ <em>own</em> location pages along the Texas line in eastern New Mexico: Love’s #329 Clovis on US-60, Pilot #557 Hobbs on US-62 / US-180, and Love’s #760 Eunice on NM-18. Useful for U-Haul and PPM moves to or from Cannon AFB, RVs and fifth-wheels crossing to Lubbock or Midland–Odessa, and horse and stock trailers in dairy and ranch country.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · Curry &amp; Lea Counties NM</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  {dedicated_block}

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scales in eastern New Mexico</h2>
  <p class="section-note">We list only stops verified on the operator’s own location page. All three pages list a CAT Scale and say the store is open 24 hours; none publishes a CAT-staffing schedule. Clovis is about 140 miles north of Hobbs, so these are separate weigh points rather than one cluster: Clovis covers US-60 / US-84 and Cannon AFB, Hobbs and Eunice cover the Lea County oilfield. North on US-54 / I-40, the nearest verified stop is Love’s #262 Tucumcari on <a href="/tucumcari-glenrio/">Tucumcari / Glenrio / I-40</a>. 2,000 lb floor. No corner weights. Weigh the whole rig, then drop the trailer and weigh again if you need a trailer-only number.</p>
  <div class="cards">{cards_c}</div>
  </div>
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>New Mexico ports of entry on US-60, US-62 and the other Texas-line crossings are for commercial vehicles — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, boat, horse trailer, or PPM load. Follow posted signs; do not treat this directory as a bypass guide.</p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Any dedicated public scale house in Curry, Roosevelt, Lea, Eddy or Chaves County with an operator page that sells walk-up weighmaster certificates. CAT-scale staffing hours at all three stops. Roswell, Artesia and Carlsbad stops have no own-page CAT verified yet. Livestock policy everywhere.</p>
  </div>
  <p class="cite">Sources: <a href="https://www.loves.com/locations/nm/clovis/loves-travel-stop-clovis-329">Love’s #329 Clovis</a> · <a href="https://locations.pilotflyingj.com/us/nm/hobbs/3710-w-carlsbad-hwy">Pilot #557 Hobbs</a> · <a href="https://www.loves.com/locations/nm/eunice/loves-travel-stop-eunice-760">Love’s #760 Eunice</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. Checked {CHECKED_HUMAN}.</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/tucumcari-glenrio/">Tucumcari / Glenrio / I-40 public scales</a></li>
      <li><a href="/moriarty-santa-rosa/">Moriarty / Santa Rosa / I-40 public scales</a></li>
      <li><a href="/las-cruces-deming-lordsburg/">Las Cruces / Deming / Lordsburg / I-10 public scales</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">Why CAT has a 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(che)


def antelope_valley_body():
    order_dedicated = [
        "scaleregistry-lancaster-80",
        "sierra-gas-scale",
    ]
    order_cat = [
        "pilot-1267-palmdale",
    ]
    order_call = [
        "higrade-lancaster",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    dedicated = [by_id[i] for i in order_dedicated if i in by_id]
    cat = [by_id[i] for i in order_cat if i in by_id]
    call = [by_id[i] for i in order_call if i in by_id]
    av = dedicated + cat + call
    cards_d = "\n".join(card(s) for s in dedicated)
    cards_c = "\n".join(card(s) for s in cat)
    rows = "\n".join(compact_row(s) for s in call)
    n = len(av)
    call_block = ""
    if call:
        call_block = f"""
  <div data-filter-section>
  <h2 class="section-h" id="call-first">Call first — quarry</h2>
  <p class="section-note">Materials / quarry scale. CDFA lists it; public walk-up for a civilian weighmaster ticket is not verified. Call before you drive a U-Haul, RV, or horse trailer here.</p>
  <table class="compact">
    <caption>Antelope Valley — call first</caption>
    <thead><tr><th>Place</th><th>Phone</th><th>Type</th><th>Walk-up</th></tr></thead>
    <tbody>{rows}</tbody>
  </table>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Antelope Valley · Palmdale · Lancaster · Pearblossom Hwy · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in the Antelope Valley (Palmdale / Lancaster)</h1>
    <p class="lede">Two dedicated / walk-up-style houses already on the Los Angeles County list (ScaleRegistry’s 80′ Lancaster public scales and Sierra Gas &amp; Scale), plus one newly verified CAT Scale on Pilot Flying J’s <em>own</em> Palmdale / Pearblossom Hwy location page: Pilot #1267. Hi-Grade Materials (Lancaster) stays call-first. CDFA Los Angeles (c=19) still loads for the county page; we did not invent hours or fees. I-15 High Desert CAT stops (Hesperia / Barstow) stay on the <a href="/i-15/">I-15 / High Desert</a> page.</p>
    <p class="meta-line">{n} verified listings · {len(dedicated)} dedicated / walk-up houses · {len(cat)} CAT stop · {len(call)} call-first</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div data-filter-section>
  <h2 class="section-h" id="dedicated">Dedicated / walk-up public scales</h2>
  <p class="section-note">ScaleRegistry lists an 80′ public scale on Trevor Ave in Lancaster (hours and fees not published there — call first). Sierra Gas &amp; Scale appears on the CDFA Los Angeles table as a gas/diesel site with a public truck scale. Livestock policy unknown at both. Not DOT stations.</p>
  <div class="cards">{cards_d}</div>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Pilot (Palmdale)</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Pilot #1267 Palmdale lists CAT Scale among amenities and the FAQ confirms a CAT scale. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>
  {call_block}
  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Hours, fees, and livestock at the Lancaster 80′ house and Sierra Gas &amp; Scale. Whether Hi-Grade will weigh a civilian trailer. CAT staffing at Pilot #1267 (store listed 24h ≠ published scale schedule). Temecula / Corona Love’s still deferred (no own-page CAT confirmation used). Ventura / Santa Barbara remain thin (industrial / quarry / ag only). Hwy 58 Mojave corridor CAT stops ship on the <a href="/mojave/">Mojave / Hwy 58</a> page.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/ca/palmdale/5231-pearblossom-hwy">Pilot #1267 Palmdale</a> · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · <a href="https://apps1.cdfa.ca.gov/publicscales/view.aspx?c=19">CDFA Los Angeles public scales (c=19)</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished)</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/">Los Angeles County public scales</a></li>
      <li><a href="/mojave/">Mojave / Hwy 58 public scales</a></li>
      <li><a href="/i-15/">I-15 / High Desert public scales</a></li>
      <li><a href="/grapevine/">Grapevine / I-5 mid-CA public scales</a></li>
      <li><a href="/inland-empire/">Inland Empire public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(av)




def mojave_body():
    order_cat = [
        "pilot-1094-tehachapi",
        "loves-392-tehachapi",
        "loves-755-boron",
        "pilot-200-boron",
    ]
    by_id = {s["id"]: s for s in STATIONS}
    cat = [by_id[i] for i in order_cat if i in by_id]
    moj = cat
    cards_c = "\n".join(card(s) for s in cat)
    n = len(moj)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Mojave · Hwy 58 · Tehachapi · Boron · Kern County · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales on Hwy 58 (Mojave / Tehachapi / Boron)</h1>
    <p class="lede">Four CAT Scales verified on Pilot Flying J and Love’s <em>own</em> location pages on the CA-58 corridor between Tehachapi and Boron: Pilot #1094 and Love’s #392 at Tehachapi Exit 151, then Love’s #755 and Pilot #200 at Boron. No ScaleRegistry dedicated walk-up house on this stretch. CDFA Kern grid did not load on this compile (WAF blocked). Barstow I-15 CAT stops stay on the <a href="/i-15/">I-15 / High Desert</a> page — not re-listed here. Antelope Valley / Pearblossom stays on <a href="/antelope-valley/">Antelope Valley</a>.</p>
    <p class="meta-line">{n} verified listings · 0 dedicated houses · {len(cat)} CAT stops · CDFA Kern grid not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}
  <div class="box box-call" id="dedicated">
    <h2>No verified dedicated public scale house on this Hwy 58 stretch</h2>
    <p>ScaleRegistry’s California public-weighing list does not show a dedicated civilian ticket shop in Tehachapi / Mojave / Boron. Nearest corridor houses we already list are on <a href="/antelope-valley/">Antelope Valley</a> (Lancaster) and <a href="/central-valley/">Central Valley</a> (Selma / Merced). We are not inventing a walk-up house from third-party trucker directories.</p>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Pilot and Love’s (west to east)</h2>
  <p class="section-note">We list only corridor CAT stops verified on the operator’s own location page. Tehachapi Exit 151: Pilot #1094 and Love’s #392. Boron / Hwy 58: Love’s #755 (Exit 199) and Pilot #200 (US-395 &amp; CA-58). 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA Kern public-scale grid (blocked on this compile). Any dedicated walk-up weighmaster house in Mojave / California City / Tehachapi with an operator page. Livestock policy. CAT staffing schedules (store 24h ≠ published scale hours). Other Hwy 58 CAT stops west toward Bakersfield already appear on the <a href="/central-valley/">Central Valley</a> page when they are Kern CAT rows.</p>
  </div>
  <p class="cite">Sources: <a href="https://locations.pilotflyingj.com/us/ca/tehachapi/1668-e-tehachapi-blvd">Pilot #1094 Tehachapi</a> · <a href="https://www.loves.com/locations/ca/tehachapi/loves-travel-stop-tehachapi-392">Love’s #392 Tehachapi</a> · <a href="https://www.loves.com/locations/ca/boron/loves-travel-stop-boron-755">Love’s #755 Boron</a> · <a href="https://locations.pilotflyingj.com/us/ca/boron/5725-ca-58">Pilot #200 Boron</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · CDFA Kern grid: blocked</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/antelope-valley/">Antelope Valley public scales</a></li>
      <li><a href="/i-15/">I-15 / High Desert public scales</a></li>
      <li><a href="/central-valley/">Central Valley public scales</a></li>
      <li><a href="/grapevine/">Grapevine / I-5 mid-CA public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(moj)




def cv_body():
    cv = [s for s in STATIONS if s["county"] in ("kern", "fresno", "merced")]
    dedicated = [s for s in cv if s["display_group"] == "dedicated"]
    cat = [s for s in cv if s["display_group"] == "cat"]
    call = [s for s in cv if s["display_group"] == "call_first"]
    enf = [s for s in cv if s["display_group"] == "enforcement"]
    cards_d = "\n".join(card(s) for s in dedicated)
    cards_c = "\n".join(card(s) for s in cat)
    rows = "\n".join(compact_row(s) for s in sorted(call, key=lambda x: (x["city"], x["name"]))) if call else ""
    n = len(cv)
    n_kern = sum(1 for s in cv if s["county"] == "kern")
    n_fresno = sum(1 for s in cv if s["county"] == "fresno")
    n_merced = sum(1 for s in cv if s["county"] == "merced")
    call_block = ""
    if call:
        call_block = f"""
  <div data-filter-section>
  <h2 class="section-h" id="call-first">Call first</h2>
  <p class="section-note">Industrial / landfill / plant rows only when an official page mentions public weighing.</p>
  <table class="compact">
    <caption>Central Valley — call first</caption>
    <thead><tr><th>Place</th><th>Phone</th><th>Type</th><th>Walk-up</th></tr></thead>
    <tbody>{rows}</tbody>
  </table>
  </div>
"""
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Central Valley · Kern · Fresno · Merced · listings checked {CHECKED_HUMAN}</p>
    <h1>Public scales in California’s Central Valley</h1>
    <p class="lede">Two dedicated public houses on ScaleRegistry (Selma with an operator site; Merced Highway 59 with address and phone), Merced-county CAT including TA Livingston #0170 and the Santa Nella cluster, plus Kern County CAT Scales verified on Pilot Flying J and Love’s <em>own</em> location pages (Bakersfield Zachary, Bakersfield Taft Hwy, Lost Hills I-5, plus the Hwy 58 Tehachapi–Boron cluster also featured on <a href="/mojave/">Mojave / Hwy 58</a>). CDFA Kern (c=15), Fresno, and Merced facility grids did not load on this compile (WAF blocked), so this is not a full county table.</p>
    <p class="meta-line">{n} verified listings · {n_kern} Kern · {n_fresno} Fresno · {n_merced} Merced · {len(dedicated)} dedicated houses · {len(cat)} CAT stops · CDFA county grids not loaded</p>
  </div>
</section>
<div class="wrap prose">
  {filters()}

  <div data-filter-section>
  <h2 class="section-h" id="dedicated">Dedicated public scales</h2>
  <p class="section-note">Selma’s operator site sells certified weights to professional drivers. Highway 59 Scales in Merced is on ScaleRegistry the same way Colton and Lancaster are — address and phone, no published hours. Call before you drive either house with a civilian rig.</p>
  <div class="cards two">{cards_d}</div>
  </div>

  <div data-filter-section>
  <h2 class="section-h" id="cat">CAT Scale at Pilot and Love’s (Kern)</h2>
  <p class="section-note">We list only Central Valley CAT stops verified on the operator’s own location page. Pilot #613 (Bakersfield / Zachary) and Flying J #616 (Lebec / Grapevine) publish CAT Scale. Love’s #830 (Bakersfield / Taft Hwy), #230 (Lost Hills), #392 (Tehachapi), and #441 (Santa Nella) each list CAT Scales. For the Grapevine-to-Patterson I-5 stretch as its own trip page, see <a href="/grapevine/">Grapevine / I-5 mid-CA</a>. Two other Bakersfield Pilot/dealer pages on the city list did not publish CAT amenities on an earlier compile, so they stay omitted. Use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> for other stops. 2,000 lb floor. No corner weights. Do not unload horses at a truck stop. In California, go inside for a printed weighmaster certificate when you need one.</p>
  <div class="cards two">{cards_c}</div>
  </div>

  {call_block}

  <hr class="hazard">
  <div class="box box-warn" id="do-not-go">
    <h2>Do not go here for a ticket</h2>
    <p>California Commercial Vehicle Enforcement Facilities (CHP weigh stations) are for commercial enforcement — not a place to buy a civilian weighmaster ticket for a U-Haul, RV, horse trailer, or PPM load. See Caltrans’ weigh-station primer and follow posted signs; do not treat this directory as a bypass guide.</p>
    <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans — Weigh-Stations (Enforcement Facilities)</a></p>
  </div>

  <div class="box box-call">
    <h3>What we still need to verify</h3>
    <p>Full CDFA Kern (c=15), Fresno, and Merced public-scale grids (blocked on this compile). Hours, fees, and livestock policy at Highway 59 Scales. Whether Selma will weigh a walk-up U-Haul / horse trailer / PPM (operator site speaks to professional truck drivers). Other Pilot / Flying J / Love’s / TA CAT stops on I-5 and Hwy 99 whose own pages list CAT. Kern / Fresno / Merced landfill or transfer gates that publish a civilian weighmaster ticket — omitted until an official page says so. Lat/lng for Selma and Merced houses.</p>
  </div>
  <p class="cite">Sources: <a href="https://selmacertifiedpublicscale.com/">Selma Certified Public Scale</a> · <a href="https://scaleregistry.com/public-scales.html">ScaleRegistry public scales</a> · <a href="https://locations.pilotflyingj.com/us/ca/bakersfield/17047-zachary-ave">Pilot #613 Bakersfield</a> · <a href="https://www.loves.com/locations/ca/bakersfield/loves-travel-stop-bakersfield-830">Love’s #830 Bakersfield</a> · <a href="https://www.loves.com/locations/ca/lost-hills/loves-travel-stop-lost-hills-230">Love’s #230 Lost Hills</a> · <a href="https://www.loves.com/locations/ca/tehachapi/loves-travel-stop-tehachapi-392">Love’s #392 Tehachapi</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a> (linked, not republished) · CDFA Kern/Fresno/Merced grids: blocked</p>
  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/merced/">Merced / Hwy 99 public scales</a></li>
      <li><a href="/fresno/">Fresno / Hwy 99 · I-5 public scales</a></li>
      <li><a href="/los-angeles/">Los Angeles County public scales</a></li>
      <li><a href="/inland-empire/">Inland Empire public scales</a></li>
      <li><a href="/phoenix/">Phoenix metro public scales</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/ppm-dity-southern-california/">Military PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
""" + map_script(cv)



def page_rv():
    return """
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">How-to · CAT Scale</p>
    <h1>How to weigh an RV or fifth-wheel at a CAT Scale</h1>
    <p class="lede">CAT Scale will give you steer, drive, and trailer axle weights plus a gross. It will not give you corner or individual wheel weights. The scale will not run under 2,000 lb. In California, pick up a printed ticket if you need a weighmaster certificate.</p>
  </div>
</section>
<div class="wrap prose">
  <h2>What CAT actually measures</h2>
  <p>A CAT Scale is three platforms. CAT’s own diagrams put the steer axle on platform 1, the drive axle on platform 2, and the trailer (or tow car) on platform 3. For a motorhome, CAT says the coach must be completely on the scale, steer on 1, drive on 2, platform 3 likely empty. Same idea for a truck and fifth-wheel: truck on 1 and 2, trailer on 3.</p>
  <blockquote>Our scales can give you axle weights and a total gross weight, however, they cannot weigh each corner of the vehicle. We cannot provide individual wheel weights and, to prevent damage to your vehicle as well as our scales, do not allow that type of weighing.<cite> — CAT Scale, How To Weigh (motorhome)</cite></blockquote>
  <p>If you need corner weights for tire loading or a weight-distribution hitch setup, CAT is the wrong tool. Dedicated public houses sometimes offer axle splits; portable wheel scales are a different product. RV owners on the Grand Design owners’ forum work around CAT’s three-platform limit by weighing the truck alone, then the combination, and subtracting to get pin or tongue weight — that is owner math, not a CAT corner-weight service. Our <a href="/guides/tongue-weight/">tongue weight guide</a> walks through that math.</p>
  <p class="cite">Sources: <a href="https://catscale.com/how-to-weigh/">catscale.com/how-to-weigh</a> · <a href="https://www.mygrandrv.com/threads/weighing-on-a-cat-scale.52312/">Weighing on a CAT Scale? (Grand Design forum, 2020)</a></p>

  <h2>The 2,000 lb floor</h2>
  <p>CAT: “Our scales are set to a weight threshold of 2,000 lbs. If your vehicle or combination is estimated to be lighter than 2,000 lbs, please call our 24-Hour Help Desk.” A toad-less class B, an empty motorcycle trailer, or a car on the way to the DMV may not register. For those, use a dedicated public scale house (see <a href="/cat-2000-lb-minimum/">What CAT’s 2,000 lb minimum means</a>).</p>
  <p>CAT’s FAQ also states a CAT Scale can weigh vehicles between 2,000 lb and 200,000 lb.</p>

  <h2>Positioning, in plain language</h2>
  <ul>
    <li><strong>Motorhome:</strong> whole coach on the scale; steer platform 1, drive platform 2.</li>
    <li><strong>Motorhome + tow car:</strong> coach on 1 and 2, toad on 3.</li>
    <li><strong>Truck + fifth-wheel or travel trailer:</strong> steer 1, drive 2, trailer 3. Combination must be completely on the scale.</li>
    <li><strong>Truck + boat:</strong> CAT publishes a truck-and-boat diagram — trailer on platform 3.</li>
    <li><strong>Tag-axle motorhome:</strong> CAT says call 1-877-228-7225 ext. 6 rather than guessing.</li>
  </ul>
  <p>Use the intercom on the scale. Then go inside for the ticket. CAT will not alter a ticket after it is printed.</p>

  <h2>Printed ticket in California</h2>
  <p>If you are being paid by weight or registering a vehicle with the California DMV, CAT says you need a California Weighmaster Certificate, not only the guaranteed CAT ticket. CAT published these CA prices on its FAQ (checked 29 Aug 2026): Weighmaster Certificate $30.50 first weigh / $10.50 reweigh at the same location within 24 hours; California Guaranteed ticket $15.25 / $5.25. Confirm at the booth — prices move.</p>
  <p>The Weigh My Truck app PDF is <strong>not</strong> a California Weighmaster Certificate. CAT and the Weigh My Truck help page both say California requires information the app does not capture. Go inside and get the printed certificate.</p>
  <p class="cite"><a href="https://catscale.com/faqs/when-do-i-need-a-california-weighmaster-certificate/">CAT: When do I need a California Weighmaster Certificate?</a> · <a href="https://weighmytruck.com/Help">Weigh My Truck Help/FAQ</a></p>
  <p>For DMV registrations, what must be printed on the certificate, and which scales issue one, see <a href="/guides/weight-certificate/">where to get a certified weight certificate</a>.</p>

  <h2>Where to do this in Los Angeles County</h2>
  <p>Verified on this site: Montebello CAT Scale (on the CDFA list) and Pilot Castaic (CDFA + Pilot location page lists CAT Scale). Harbor, Bandini, and Commerce are CDFA truck-stop scales that may not be CAT-branded — call. For a house that will weigh a light RV or a toad under 2,000 lb, use Certified Scales, Rawlins, Santa Fe Springs, or Allstate Logistics instead.</p>
  <p>Prices, reweigh rules, and the free app: <a href="/guides/cat-scale-cost/">how much a CAT Scale costs</a>.</p>
  <p><a href="/los-angeles/">Los Angeles County listings</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a></p>
</div>
</main>
"""


def page_ppm():
    return """
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Southern California · military move</p>
    <h1>PPM / DITY weight tickets in Southern California</h1>
    <p class="lede">A Personally Procured Move pays on the difference between empty and full certified weights. In California, that usually means a printed weighmaster certificate with a weighmaster signature — not a phone PDF. Confirm every field with your Transportation Office before you pull onto a scale.</p>
  </div>
</section>
<div class="wrap prose">
  <div class="box box-call">
    <p>This page describes how public scales and CAT talk about tickets. It is not legal advice and it is not a substitute for your branch’s PPM instructions. If a ticket is wrong, finance offices are not gentle. Start with your Transportation Office, then weigh.</p>
  </div>

  <h2>Empty, then full, same combination</h2>
  <p>You need at least two tickets: empty (tare) before household goods go on, and full (gross) after. Same vehicle and trailer combination both times. Fuel the same way both times. People and pets out. CAT’s DITY FAQ says no appointment is required at a CAT Scale: split the vehicle on platforms 1 and 2, use the intercom, then go inside for the ticket and check the weighmaster signature before you leave the lot.</p>

  <h2>What CAT will print for a military move</h2>
  <p>CAT publishes the prompts the cashier asks and the answers many service members use (verify with your TO — branches differ):</p>
  <ul>
    <li>Truck/Tractor # — license plate</li>
    <li>Company name — branch of service</li>
    <li>Trailer # — rank</li>
    <li>Commodity — name and last four of SSN</li>
  </ul>
  <p>CAT: the weighmaster must sign; signatures usually print automatically; tickets cannot be edited after printing. If you lose a CAT ticket, CAT says it keeps electronic records of sold tickets for seven years and has a ticket-copy request form.</p>
  <p class="cite">Source: <a href="https://catscale.com/contact-us/faq/">CAT Scale FAQ, “What do I need printed on my scale ticket for a Military Move (DITY Move)?”</a></p>

  <h2>California printed certificate vs Weigh My Truck PDF</h2>
  <p>Weigh My Truck will email a PDF that CAT says is certified in every state <strong>except California</strong>. California Weighmaster Certificates need information the app does not capture. If you weigh in California for a PPM, go inside and get the printed California Weighmaster Certificate. CAT’s CA FAQ (checked 29 Aug 2026) lists $30.50 for a first weighmaster certificate and $10.50 for a same-location reweigh within 24 hours. Confirm the number on the booth sign.</p>
  <p class="cite"><a href="https://weighmytruck.com/Help">weighmytruck.com/Help</a> · <a href="https://catscale.com/faqs/when-do-i-need-a-california-weighmaster-certificate/">CAT California Weighmaster Certificate FAQ</a></p>

  <h2>CAT vs CDFA public house vs on-base</h2>
  <ul>
    <li><strong>CAT (Montebello, Pilot Castaic):</strong> axle weights, national brand, often the easiest Saturday option if you are over 2,000 lb. Get the printed CA certificate. Do not treat the app PDF as enough in California.</li>
    <li><strong>Dedicated CDFA public houses</strong> (Certified Scales LLC, Rawlins, Santa Fe Springs, Allstate Logistics): licensed weighmasters on the state list; better for light combinations and for people who want a clerk used to DMV and military certificates. Allstate’s operator page explicitly lists DITY/PPM. Certified Scales’ operator site mentions military DITY/PPT certificates. Hours are weekday-heavy — Rawlins Mon–Fri 6–6, Santa Fe Springs Mon–Fri 8 a.m.–midnight, Allstate North Hollywood Mon–Fri 8–5.</li>
    <li><strong>On-base scales:</strong> often free and familiar to finance, with short hours and peak-season lines. Ask your TO. We do not list installation scales here.</li>
  </ul>
  <p>Industrial CDFA listings (Covestro, Linde, quarries, scrap) are a poor PPM plan. They may refuse you, and a handwritten or incomplete ticket is a claim problem.</p>

  <h2>A longer independent guide</h2>
  <p>PCS Pay It Forward publishes a detailed walkthrough of certified weight tickets for a PPM, including branch quirks and common mistakes. Read it as a guide; we are not copying their text into this page. Your Transportation Office still owns the requirement.</p>
  <p><a href="https://pcspayitforward.com/certified-weight-tickets-ppm-move/">pcspayitforward.com — How to Get Certified Weight Tickets for a PPM Move</a></p>

  <p>Moving from outside Southern California? Read the full guide: <a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a>.</p>
  <p><a href="/los-angeles/">Los Angeles County scales</a> · <a href="/how-to-weigh-an-rv/">How CAT platforms work</a></p>
</div>
</main>
"""


GUIDE_PPM_FAQ = [
    ("Do I have to weigh empty first?",
     "No single order is universal. Navy guidance says the empty and full tickets can come from origin, destination, or a combination, while the Coast Guard requires both at origin. Many movers weigh empty at origin before loading and full right after. Ask your Transportation Office which order your branch accepts."),
    ("Can I use the Weigh My Truck app PDF for a PPM?",
     "CAT says the app PDF is certified in every state except California, where a printed California Weighmaster Certificate is needed. Outside California, ask your Transportation Office whether it accepts the PDF, and pick up the printed ticket inside anyway so you have the weighmaster signature in hand."),
    ("How much does a CAT Scale weigh cost?",
     "CAT’s published U.S. price is $15.25 for a first weigh and $5.25 for a reweigh of the same vehicle at the same scale within 24 hours. In California, a Weighmaster Certificate is $30.50 for a first weigh and $10.50 for a reweigh. DFAS lists weight ticket fees as an authorized PPM operating expense, so keep the receipt."),
    ("Do I need a separate pair of tickets for my car and the U-Haul?",
     "Yes, if both carry household goods. Army and Navy PPM handouts require an empty and a full ticket for each vehicle, and a new pair for each trip if one vehicle makes several runs."),
    ("Can I weigh at a highway weigh station?",
     "Not for a ticket. State weigh stations are enforcement sites run by the highway patrol, not counters that sell certified tickets. Use a CAT Scale, a dedicated public scale house, or an on-base scale your Transportation Office approves."),
    ("What if I lose a CAT ticket?",
     "CAT says it keeps electronic records of sold tickets for seven years and takes copy requests through its ticket-copy request form."),
]


def guide_ppm_faq_jsonld():
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in GUIDE_PPM_FAQ
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def page_guide_ppm_tickets():
    faq = "\n".join(f"  <h3>{e(q)}</h3>\n  <p>{e(a)}</p>" for q, a in GUIDE_PPM_FAQ)
    return """
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Guide · Military move · PPM (formerly DITY)</p>
    <h1>How to get PPM weight tickets for a U-Haul move</h1>
    <p class="lede">A Personally Procured Move pays on the weight you actually haul, and the only proof finance accepts is a pair of certified weight tickets: one empty, one full, for every vehicle and every trip. Here is how to get them right the first time at a CAT Scale or public scale, with the rules quoted from DFAS, Military OneSource, Army and Navy transportation offices, and CAT Scale itself.</p>
  </div>
</section>
<div class="wrap prose">
  <div class="box box-call">
    <p>This guide summarizes published government and CAT Scale pages. It is not legal or entitlement advice, and branch rules differ. <strong>Your Transportation Office (TO) owns the requirement.</strong> Ask them before you weigh, especially about towing a car and which order to weigh in.</p>
  </div>

  <h2>What the government actually asks for</h2>
  <p>DFAS lists the PPM paperwork plainly: your orders, the DD 1351-2 travel voucher, the DD 2278 from the Transportation Office, a paid rental agreement, vehicle registration if you used your own vehicle or trailer, and <strong>copies of certified weight tickets, one for the gross (full) weight and one for the tare (empty) weight</strong>. Your shipment weight is the difference between the two.</p>
  <p>Military OneSource adds that the tickets must come from a certified weigh station, that you need a pair for each segment of the move (including multiple TDY trips en route), and that privately owned truck scales are an accepted place to get them. It also says you have 45 days from the planned move start date to turn in your paperwork, so weigh carefully the first time.</p>
  <p>One detail that saves money: DFAS lists <strong>weight ticket fees</strong> as an authorized operating expense, next to the truck rental, fuel, and packing supplies. Keep the scale receipt with the ticket.</p>
  <p class="cite">Sources: <a href="https://www.dfas.mil/MilitaryMembers/travelpay/armypcs/dityppmmoves/">DFAS, Personally Procured Moves (PPM)</a> · <a href="https://www.militaryonesource.mil/moving-pcs/plan-to-move/military-pcs-moving-faqs/">Military OneSource, PCS and Moving FAQs</a></p>

  <h2>Step by step: the empty ticket and the full ticket</h2>
  <ol>
    <li><strong>Pick up the U-Haul and hook up anything it will tow.</strong> Fort Hood’s weight-ticket handout says a rental truck and trailer must be weighed together, both empty and full. Weigh the exact combination you will drive.</li>
    <li><strong>Fuel.</strong> Fort Hood’s handout shows a full tank for both weighs. Navy guidance says the tanks should be full at each weighing, or, if the empty weigh comes first, no fuel may be added between the two weighs. The point is the same: fuel should not change your household-goods weight.</li>
    <li><strong>Everybody out.</strong> Navy guidance says no passengers in the vehicle when it is weighed. That includes pets.</li>
    <li><strong>Weigh empty</strong> before a single box goes in. Have the ticket marked EMPTY.</li>
    <li><strong>Load, then weigh full</strong> with the same truck, the same trailer, and the same fuel rule. Have it marked FULL.</li>
    <li><strong>Check both tickets before you leave the lot</strong>: legible, weighmaster signature present, your identification on it, EMPTY or FULL plus the vehicle described.</li>
  </ol>
  <p>Navy guidance allows the empty and full tickets to come from origin, destination, or a combination. A NAVSUP checklist notes the Coast Guard wants both at origin. If you plan to weigh full at origin and empty at destination after unloading, confirm that with your TO first.</p>
  <p class="cite">Sources: <a href="https://home.army.mil/hood/9217/7513/9573/how_to_weigh.pdf">Fort Hood, How to Obtain Proper Weight Tickets (PDF)</a> · <a href="https://www.navsup.navy.mil/Portals/65/HHG/Documents/PPM-Handout-V.10.pdf">NAVSUP PPM handout (PDF)</a> · <a href="https://www.navsup.navy.mil/Portals/65/HHG/Documents/PPM/PPM_Checklist_24_Jul_18.pdf">NAVSUP PPM checklist (PDF)</a></p>

  <h2>Towing a car behind the U-Haul</h2>
  <p>This is where published guidance disagrees, so ask before you weigh. Fort Hood’s handout says a rental truck pulling an auto transport with your car on it is weighed together, car included, empty and full. The Navy handout says that if you are towing a personal vehicle behind a rental, detach it before getting weight tickets. Either way, the rule that never changes is consistency: the empty and full tickets have to describe the same combination, or the difference is meaningless.</p>

  <h2>More than one vehicle, or more than one trip</h2>
  <p>Every vehicle that carries household goods needs its own empty and full pair. Fort Hood’s PPM packet checklist calls for original weight tickets, empty and full, for each vehicle. NAVSUP says each conveyance, meaning each trip or vehicle, must be supported by a full and an empty ticket, and a local move needs one pair for each trip. So if you drive a 15-foot U-Haul and also pack your pickup, that is four tickets. If the U-Haul makes two runs across town, that is two pairs for the truck.</p>
  <p class="cite">Source: <a href="https://home.army.mil/hood/5817/5494/7369/PPM_PACKET_TURN-IN_HANDOUT_AUG_2025.pdf">Fort Hood, PPM Packet Turn-In handout, Aug 2025 (PDF)</a></p>

  <h2>What has to be printed on the ticket</h2>
  <p>Fort Hood’s turn-in handout says every weight ticket must show your <strong>name, rank, and last four of your SSN</strong>, and be marked <strong>EMPTY or FULL with the vehicle type</strong>, with examples like “POV &amp; rental trailer EMPTY” or “Rental truck FULL.” NAVSUP’s checklist adds that tickets must be certified, legible, unaltered, and descriptive enough to identify the vehicle.</p>
  <p>At a CAT Scale, the cashier asks for information through fixed fields. CAT’s DITY Move Tips page lists the common military answers:</p>
  <ul>
    <li>Truck/Tractor #: license plate</li>
    <li>Company name: branch of service</li>
    <li>Trailer #: rank</li>
    <li>Commodity: name and last four of SSN</li>
  </ul>
  <p>CAT’s Weigh My Truck help page suggests a different layout (name, grade, and last four under company name, and “Military Move” as the commodity). Both pages tell you to verify what your branch requires, so ask your TO which version it wants and say it the same way at both weighs. CAT is firm on two things: <strong>the weighmaster must sign the ticket</strong> (it usually prints automatically, so double-check), and tickets cannot be edited after they print because they are legal documents.</p>
  <p class="cite">Sources: <a href="https://catscale.com/contact-us/dity-move-tips/">CAT Scale, DITY Move Tips</a> · <a href="https://catscale.com/contact-us/faq/">CAT Scale FAQ</a> · <a href="https://weighmytruck.com/Help">Weigh My Truck Help</a></p>

  <h2>How a CAT weigh works, and what it costs</h2>
  <p>CAT says no appointment is needed. Pull on with the vehicle split between platform 1 and platform 2 (platform 1 is closest to the intercom sign), press the intercom button, give the cashier your information, pull off, and go inside for the ticket. A trailer goes on platform 3.</p>
  <p>CAT publishes U.S. pricing of <strong>$15.25 for a first weigh and $5.25 for a reweigh</strong>. Its reweigh rule requires the same vehicle, the same scale, the full-price ticket presented, and a reweigh within 24 hours. If you weigh empty, load nearby, and come back to the same scale the same day, ask the cashier whether the full weigh rings up as a reweigh.</p>
  <p><strong>California is different.</strong> CAT says a California Weighmaster Certificate is needed when you are being paid by weight, and lists it at $30.50 for a first weigh and $10.50 for a reweigh. The Weigh My Truck app PDF is certified everywhere except California, so in California go inside for the printed certificate. Prices were checked on CAT’s pages on 14 Oct 2026; confirm at the booth. Our <a href="/ppm-dity-southern-california/">Southern California PPM page</a> covers the California details and local scale houses. For more on prices and reweigh rules, see <a href="/guides/cat-scale-cost/">how much a CAT Scale costs</a>.</p>
  <p>A loaded box truck is normally well above CAT’s 2,000 lb floor. A car alone, or a small empty trailer, may not be, so see <a href="/cat-2000-lb-minimum/">what CAT’s 2,000 lb minimum means</a>.</p>

  <h2>Where to weigh: CAT, public scale house, or on base</h2>
  <ul>
    <li><strong>CAT Scales at truck stops</strong> are open long hours and need no appointment, which makes them the easiest weekend option for most U-Haul moves.</li>
    <li><strong>Dedicated public scale houses</strong> have licensed weighmasters used to DMV and military certificates, and they handle light vehicles CAT will not. Hours are usually weekday-heavy.</li>
    <li><strong>On-base scales</strong> may be available. Ask your TO; we do not list installation scales.</li>
    <li><strong>Not a highway weigh station.</strong> Those are enforcement sites, not ticket counters. Rental box trucks can still be required to stop at open stations in some states, which is a separate thing. See <a href="/public-scale-vs-weigh-station/">public scale vs highway weigh station</a>.</li>
  </ul>

  <h2>Find a scale near your duty station or route</h2>
  <p>Every WeighHere listing links to its source, and CAT locations are verified on the operator’s own page. A few areas where PPM movers often start or pass through:</p>
  <ul>
    <li>Southern California: <a href="/san-diego/">San Diego County</a>, <a href="/inland-empire/">Inland Empire</a>, <a href="/los-angeles/">Los Angeles County</a>, <a href="/i-15/">I-15 / High Desert (Barstow, Hesperia)</a>, <a href="/mojave/">Mojave / Boron / Tehachapi</a></li>
    <li>Northern and Central California: <a href="/sacramento/">Sacramento approaches</a>, <a href="/highway-99/">Stockton / Lodi</a>, <a href="/salinas/">Salinas / US-101</a>, <a href="/bakersfield/">Bakersfield</a></li>
    <li>Arizona: <a href="/phoenix/">Phoenix metro</a>, <a href="/tucson-benson/">Tucson / Benson</a>, <a href="/gila-bend-yuma/">Gila Bend / Yuma</a></li>
    <li>New Mexico: <a href="/gallup-milan/">Gallup / Jamestown / Milan / I-40</a>, <a href="/albuquerque/">Albuquerque / I-40 · I-25</a>, <a href="/moriarty-santa-rosa/">Moriarty / Santa Rosa / I-40</a>, <a href="/tucumcari-glenrio/">Tucumcari / Glenrio / I-40</a>, <a href="/belen-truth-or-consequences/">Belen / Truth or Consequences / I-25</a>, <a href="/las-cruces-deming-lordsburg/">Las Cruces / Deming / Lordsburg / I-10</a>, <a href="/clovis-hobbs-eunice/">Clovis / Hobbs / Eunice (eastern NM)</a></li>
    <li>Nevada: <a href="/las-vegas/">Las Vegas / I-15</a>, <a href="/reno-sparks/">Reno / Sparks / Fernley</a></li>
    <li>Utah, Idaho, Washington and Oregon: <a href="/brigham-ogden/">Ogden / Brigham City</a>, <a href="/springville-salt-lake/">Salt Lake City</a>, <a href="/boise-treasure-valley/">Boise / Mountain Home / I-84</a>, <a href="/twin-falls-burley/">Twin Falls / Burley / I-84</a>, <a href="/spokane-post-falls/">Spokane / Post Falls / I-90</a>, <a href="/north-bend-ellensburg/">North Bend / Ellensburg / I-90</a>, <a href="/moses-lake-ritzville/">Moses Lake / Ritzville / I-90</a>, <a href="/pasco-prosser/">Pasco / Prosser / Tri-Cities</a>, <a href="/portland-troutdale/">Portland / Troutdale / Aurora</a>, <a href="/eugene-albany-roseburg/">Albany / Eugene / Roseburg</a>, <a href="/ontario-baker-city/">Ontario / Baker City / I-84</a>, <a href="/madras-klamath-falls/">Madras / Klamath Falls / US-97</a>, <a href="/biggs-boardman-stanfield/">Biggs / Boardman / Stanfield / I-84</a>, <a href="/medford-central-point/">Medford / Central Point / I-5</a></li>
  </ul>
  <p>Outside our coverage, use the <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>, or see <a href="/">all WeighHere areas</a>.</p>

  <h2>Mistakes that get tickets rejected</h2>
  <ul>
    <li>No weighmaster signature, or a ticket you cannot read.</li>
    <li>Not marked EMPTY or FULL, or no vehicle description.</li>
    <li>Different combinations on the two tickets, such as a trailer on the full weigh but not the empty.</li>
    <li>Passengers aboard, or fuel added between weighs.</li>
    <li>One pair of tickets for two vehicles or two trips.</li>
    <li>A phone PDF in California instead of the printed Weighmaster Certificate.</li>
    <li>Losing the originals. Fort Hood asks for original tickets, and every office says keep copies.</li>
  </ul>

  <h2>Frequently asked questions</h2>
""" + faq + """

  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/ppm-dity-southern-california/">PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/how-to-weigh-an-rv/">How CAT’s three platforms work</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/cat-2000-lb-minimum/">CAT Scale 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
"""


GUIDE_TONGUE_FAQ = [
    ("Can a CAT Scale weigh my trailer tongue directly?",
     "No. A CAT Scale reads platform weights, not the load on your hitch ball. You find tongue weight by comparing two weighs of the tow vehicle: once hitched and once alone. The difference on the tow vehicle’s axles is the weight the trailer was putting on it."),
    ("What should tongue weight be on a travel trailer?",
     "Follow your tow vehicle and trailer manuals first. Nissan’s 2026 towing guide, for example, says to keep conventional tongue load between 10% and 15% of the actual trailer weight and never above the vehicle’s maximum tongue load. Fifth-wheel and gooseneck hitches use different ranges, so check your own manual."),
    ("Is the trailer’s dry weight good enough?",
     "No. Oregon DOT’s towing brochure notes that manufacturers often publish a dry or empty weight, but to choose a tow vehicle and hitch you need to know what the trailer weighs fully loaded. Weigh it packed the way you travel."),
    ("Do I have to unhook the trailer on the scale?",
     "No, and you should not. Weigh the combination, pull off, drop the trailer somewhere you are allowed to park, and come back for a reweigh of the tow vehicle alone. Ask the fuel desk where you may unhook."),
    ("Does a weight-distributing hitch change the numbers?",
     "Yes. Oregon DOT explains that a weight-distributing hitch spreads tongue weight across the tow vehicle and trailer axles. The bars move load between axles, so a weigh with bars engaged shows how your axles are loaded, not the full tongue weight. Weigh once with the bars engaged to check axle ratings."),
    ("What if my trailer and truck are under 2,000 lb?",
     "CAT says its scales are set to a 2,000 lb threshold, so a small utility trailer on its own may not register. Weigh it hitched, or use a dedicated public scale house. Call CAT’s help desk at 1-877-228-7225, ext. 6, if you are unsure."),
]


def guide_tongue_faq_jsonld():
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in GUIDE_TONGUE_FAQ
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def page_guide_tongue():
    faq = "\n".join(f"  <h3>{e(q)}</h3>\n  <p>{e(a)}</p>" for q, a in GUIDE_TONGUE_FAQ)
    return """
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Guide · Travel trailer · Tongue weight</p>
    <h1>How to weigh a travel trailer and check tongue weight at a CAT Scale</h1>
    <p class="lede">A truck-stop scale can tell you what your loaded travel trailer, horse trailer, boat or utility trailer really weighs, and how much of it is sitting on your hitch. It takes two passes over the scale and a little subtraction. Here is the method, the numbers to compare against, and where to find a scale.</p>
  </div>
</section>
<div class="wrap prose">
  <div class="box box-call">
    <p>This guide uses CAT Scale’s own <a href="https://catscale.com/how-to-weigh/">How To Weigh</a> page, the Oregon DOT / NHTSA brochure <a href="https://www.oregon.gov/ODOT/Safety/Documents/TowingATrailer.pdf">Towing a Trailer: Being Equipped for Safety</a>, and Nissan’s <a href="https://www.nissanusa.com/content/dam/Nissan/us/manuals-and-guides/shared/2026/2026-nissan-towing-guide.pdf">2026 Towing Guide</a>, read on 29 Oct 2026. Your own vehicle and trailer manuals always win. WeighHere is independent and not affiliated with CAT Scale Company.</p>
  </div>

  <h2>Why the sticker weight is not enough</h2>
  <p>Trailer brochures usually quote a dry weight. Oregon DOT’s towing brochure says that figure is not what matters: to pick a tow vehicle and hitch, you need to know how much the trailer weighs fully loaded, including water, propane, gear, a boat or motorcycle, and anything else you carry. The only way to know that number is to weigh the trailer packed the way you travel.</p>
  <p>Tongue weight matters just as much. Oregon DOT calls it the amount of the trailer’s weight that presses down on the hitch. Too little can make the trailer sway. Too much can take weight off the tow vehicle’s front wheels so it steers less well.</p>

  <h2>The ratings you are checking against</h2>
  <p>Find these on the tow vehicle’s door-jamb label, in its owner’s manual, and on the trailer’s VIN label. Oregon DOT defines them this way:</p>
  <table>
    <thead><tr><th>Rating</th><th>What it limits</th></tr></thead>
    <tbody>
      <tr><td>GVWR (gross vehicle weight rating)</td><td>What the tow vehicle may weigh fully loaded, including the tongue weight it carries</td></tr>
      <tr><td>GCWR (gross combination weight rating)</td><td>The tow vehicle, trailer, passengers, equipment and fuel together</td></tr>
      <tr><td>GAWR (gross axle weight rating)</td><td>What a single axle can carry. Oregon DOT says the rating on the certification label must not be exceeded</td></tr>
      <tr><td>Towing capacity and max tongue weight</td><td>Listed in the owner’s manual and can vary with equipment</td></tr>
    </tbody>
  </table>
  <p>For a conventional ball-hitch trailer, Nissan’s 2026 towing guide says to keep tongue load between 10% and 15% of the actual trailer weight, and never above the vehicle’s maximum tongue load. It adds that some trailers need different numbers, so follow the trailer maker. Fifth-wheels and goosenecks use different ranges; check your manual.</p>

  <h2>Step 1: weigh the whole rig</h2>
  <p>Load everything as you would for a trip, with full tanks if you travel that way. CAT’s instructions for a truck and trailer are to get the whole combination on the scale with the steer axle on platform 1 and the drive or rear axle on platform 2. The trailer will normally show up on platform 3. For a truck and boat, and for a truck and fifth-wheel, CAT gives the same positions.</p>
  <p>Press the intercom button, tell the weighmaster it is a first weigh, and say you will be back for a reweigh. Then pull off and pay inside. Our <a href="/guides/cat-scale-cost/">CAT Scale cost guide</a> has current prices, including the cheaper reweigh.</p>
  <p>From this ticket you get:</p>
  <ul>
    <li><strong>Gross combined weight:</strong> the total of all three platforms. Compare it with the tow vehicle’s GCWR.</li>
    <li><strong>Tow vehicle axles, hitched:</strong> platforms 1 and 2. Compare each with its GAWR, and their sum with the tow vehicle’s GVWR.</li>
    <li><strong>Trailer axles:</strong> platform 3. Compare it with the trailer’s axle ratings.</li>
  </ul>
  <p>If you use a weight-distributing hitch, do this pass with the bars set the way you tow. Oregon DOT notes that the hitch shifts tongue weight among all the axles, which is exactly what you want to check here.</p>

  <h2>Step 2: weigh the tow vehicle alone</h2>
  <p>Unhook the trailer somewhere you are allowed to leave it. Do not unhook on the scale. Ask the fuel desk where you may drop it. Then drive the tow vehicle back on with the steer axle on platform 1 and the rear axle on platform 2, and ask for a reweigh.</p>
  <p>Keep the same people and cargo in the vehicle for both passes, or the subtraction will be off.</p>

  <h2>Step 3: do the math</h2>
  <table>
    <thead><tr><th>You want</th><th>Calculation</th></tr></thead>
    <tbody>
      <tr><td>Tongue weight (what the hitch carries)</td><td>Tow vehicle hitched (platforms 1 + 2, first ticket) minus tow vehicle alone (reweigh)</td></tr>
      <tr><td>Loaded trailer weight</td><td>Gross combined weight minus tow vehicle alone</td></tr>
      <tr><td>Tongue weight as a share of trailer weight</td><td>Tongue weight ÷ loaded trailer weight × 100</td></tr>
    </tbody>
  </table>
  <p>Nissan’s guide gives its own example: for a 1,500 lb trailer, 10% is 150 lb. Run the same multiplication on your loaded trailer weight to get your target range, then compare your measured tongue weight. If you are low, Nissan says to move some load forward. If you are high, move load back or lighten the trailer, and stay under your vehicle’s maximum tongue load either way.</p>
  <p>With a weight-distributing hitch engaged, the first ticket shows how load is spread, not the full tongue weight. If you need the true tongue number, do an extra pass with the bars released before you unhook.</p>

  <h2>What a CAT Scale will not do</h2>
  <ul>
    <li><strong>Wheel or corner weights.</strong> CAT says its scales give axle and gross weights but cannot weigh each corner, and it does not allow that kind of weighing. For side-to-side balance you need a separate wheel-position weighing service. See our <a href="/how-to-weigh-an-rv/">RV and fifth-wheel page</a>.</li>
    <li><strong>Very light loads.</strong> CAT scales are set to a 2,000 lb threshold. An empty utility trailer by itself may not read. See <a href="/cat-2000-lb-minimum/">CAT’s 2,000 lb minimum</a>.</li>
    <li><strong>Ticket edits.</strong> CAT says a printed ticket is a legal document and cannot be altered afterward.</li>
  </ul>
  <p>Hauling animals? Read <a href="/horse-trailer/">weighing a horse trailer</a> before you pull into a busy truck stop. And a highway weigh station is not where you go for this. See <a href="/public-scale-vs-weigh-station/">public scale vs highway weigh station</a>.</p>

  <h2>Find a scale near you</h2>
  <p>Need the trailer’s own weight, or weighing a utility, boat, or car-hauler trailer? See <a href="/guides/where-to-weigh-a-trailer/">where to get a trailer weighed</a>.</p>
  <p>Every WeighHere listing links to its source. Popular areas for RV and trailer owners:</p>
  <ul>
    <li>California: <a href="/los-angeles/">Los Angeles County</a>, <a href="/inland-empire/">Inland Empire</a>, <a href="/san-diego/">San Diego</a>, <a href="/sacramento/">Sacramento</a>, <a href="/coachella/">Coachella Valley</a></li>
    <li>Arizona, Nevada and New Mexico: <a href="/phoenix/">Phoenix</a>, <a href="/quartzsite-ehrenberg/">Quartzsite / Ehrenberg</a>, <a href="/las-vegas/">Las Vegas</a>, <a href="/albuquerque/">Albuquerque</a>, <a href="/las-cruces-deming-lordsburg/">Las Cruces / Deming / Lordsburg</a></li>
    <li>Utah, Idaho and the Northwest: <a href="/st-george-cedar-city/">St. George / Cedar City</a>, <a href="/boise-treasure-valley/">Boise / Treasure Valley</a>, <a href="/portland-troutdale/">Portland / Troutdale</a>, <a href="/spokane-post-falls/">Spokane / Post Falls</a></li>
  </ul>
  <p>See <a href="/">all WeighHere areas</a>.</p>

  <h2>Frequently asked questions</h2>
""" + faq + """

  <p class="cite">Sources: <a href="https://catscale.com/how-to-weigh/">CAT Scale, How To Weigh</a> · <a href="https://www.oregon.gov/ODOT/Safety/Documents/TowingATrailer.pdf">Oregon DOT, Towing a Trailer: Being Equipped for Safety (PDF)</a> · <a href="https://www.nissanusa.com/content/dam/Nissan/us/manuals-and-guides/shared/2026/2026-nissan-towing-guide.pdf">Nissan 2026 Towing Guide (PDF)</a>. Read 29 Oct 2026.</p>

  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/cat-2000-lb-minimum/">CAT Scale 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
    </ul>
  </div>
</div>
</main>
"""


GUIDE_UHAUL_FAQ = [
    ("How much does an empty 26-foot U-Haul weigh?",
     "U-Haul lists the 26-foot truck at 13,140 lb empty, with a 12,859 lb max load and a 25,999 lb gross vehicle weight rating. U-Haul also says its measurements are approximate and the truck you get may vary, so weigh it if the number matters."),
    ("How much does an empty 15-foot U-Haul weigh?",
     "U-Haul lists the 15-foot truck at 8,115 lb empty, with a 6,385 lb max load and a 14,500 lb gross vehicle weight rating."),
    ("Can I use U-Haul’s published empty weight for my PPM?",
     "No. DFAS asks for certified weight tickets, one for the empty (tare) weight and one for the full (gross) weight. A number from a website is not a certified ticket. Weigh the actual truck empty, then again full."),
    ("What is the difference between max load and GVWR?",
     "GVWR (gross vehicle weight rating) is the most the loaded truck may weigh, including the truck itself. Max load is U-Haul’s figure for how much cargo you can add. For most trucks, empty weight plus max load comes out at or near the GVWR."),
    ("Do I need a CDL to drive a 26-foot U-Haul?",
     "The 26-foot truck is rated at 25,999 lb, one pound under the 26,001 lb mark FMCSA uses for Class B commercial vehicles. Do not load it past its rating. If you are unsure about your situation, ask U-Haul or your state licensing office."),
    ("Where can I weigh a U-Haul?",
     "Any certified public scale that takes walk-up customers, including CAT Scales at truck stops. CAT says its scales weigh vehicles between 2,000 and 200,000 lb, so every U-Haul truck is in range. Highway weigh stations are for enforcement, not for selling tickets."),
    ("How much does it cost to weigh a U-Haul at a CAT Scale?",
     "CAT Scale lists $15.25 for a first weigh and $5.25 for a reweigh of the same vehicle on the same scale within 24 hours (checked 4 Nov 2026). California weighmaster certificates cost more. Confirm at the fuel desk."),
]


def guide_uhaul_faq_jsonld():
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in GUIDE_UHAUL_FAQ
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def page_guide_uhaul_weight():
    faq = "\n".join(f"  <h3>{e(q)}</h3>\n  <p>{e(a)}</p>" for q, a in GUIDE_UHAUL_FAQ)
    return """
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Guide · U-Haul · Moving weight</p>
    <h1>How much does a U-Haul truck weigh? Empty weight, max load and GVWR</h1>
    <p class="lede">An empty U-Haul weighs from about 4,500 lb (the pickup) to about 13,100 lb (the 26-foot truck), according to U-Haul’s own equipment pages. Here is every size side by side, what the numbers mean for how much you can pack, and why a PPM move still needs a real empty weight ticket.</p>
  </div>
</section>
<div class="wrap prose">
  <div class="box box-call">
    <p>Figures below were read from U-Haul’s equipment pages on 4 Nov 2026. U-Haul says all rental truck measurements are approximate and the equipment you receive may vary between production models. WeighHere is independent and not affiliated with U-Haul or CAT Scale.</p>
  </div>

  <h2>U-Haul truck weights by size</h2>
  <table>
    <thead><tr><th>U-Haul vehicle</th><th>Empty weight</th><th>Max load</th><th>GVWR (gross)</th><th>Towing capacity</th></tr></thead>
    <tbody>
      <tr><td>Pickup truck</td><td>4,474 lb</td><td>2,280 lb</td><td>6,800 lb</td><td>up to 6,000 lb</td></tr>
      <tr><td>Cargo van</td><td>4,985 lb</td><td>4,030 lb</td><td>9,070 lb</td><td>not listed</td></tr>
      <tr><td>10-foot truck</td><td>5,790 lb</td><td>2,850 lb</td><td>8,600 lb</td><td>up to 6,000 lb</td></tr>
      <tr><td>15-foot truck</td><td>8,115 lb</td><td>6,385 lb</td><td>14,500 lb</td><td>up to 10,000 lb</td></tr>
      <tr><td>20-foot truck</td><td>8,800 lb</td><td>5,700 lb</td><td>14,500 lb</td><td>up to 7,500 lb</td></tr>
      <tr><td>26-foot truck</td><td>13,140 lb</td><td>12,859 lb</td><td>25,999 lb</td><td>up to 10,000 lb</td></tr>
    </tbody>
  </table>
  <p>Two things stand out. The 15-foot and 20-foot trucks share the same 14,500 lb rating, so the bigger box actually carries less: U-Haul lists 6,385 lb of load for the 15-foot truck and 5,700 lb for the 20-foot. And the 26-foot truck roughly doubles the cargo of either one.</p>
  <p class="cite">Sources: <a href="https://www.uhaul.com/Truck-Rentals/Pickup-Truck/">U-Haul pickup truck</a> · <a href="https://www.uhaul.com/Truck-Rentals/Cargo-Van/">U-Haul cargo van</a> · <a href="https://www.uhaul.com/Trucks/10ft-Moving-Truck-Rental/TM/">U-Haul 10′ truck</a> · <a href="https://www.uhaul.com/Trucks/15ft-Moving-Truck-Rental/EL/">U-Haul 15′ truck</a> · <a href="https://www.uhaul.com/Trucks/20ft-Moving-Truck-Rental/DC/">U-Haul 20′ truck</a> · <a href="https://www.uhaul.com/Trucks/26ft-Moving-Truck-Rental/JH/">U-Haul 26′ truck</a>. Read 4 Nov 2026.</p>

  <h2>What empty weight, max load and GVWR mean</h2>
  <ul>
    <li><strong>Empty weight</strong> is the truck with nothing in the box. On a scale ticket this is the tare weight.</li>
    <li><strong>GVWR</strong> (gross vehicle weight rating) is the most the truck may weigh loaded: truck, fuel, people, and everything you packed.</li>
    <li><strong>Max load</strong> is U-Haul’s figure for how much cargo you can add. For most sizes it is the GVWR minus the empty weight. On the pickup, cargo van and 10-foot truck the published numbers do not add up exactly, which is one more reason to trust a scale over a spec sheet.</li>
    <li><strong>Towing capacity</strong> is separate. A car on a tow dolly or auto transport is not part of the truck’s max load, but it is part of what the whole rig weighs on a scale.</li>
  </ul>
  <p>Your passengers count against the GVWR too. If two adults ride up front, that weight comes out of what you can put in the back.</p>

  <h2>Why the published empty weight is not enough for a PPM</h2>
  <p>If you are doing a military Personally Procured Move (PPM, formerly DITY), you are paid on the weight you actually haul. DFAS asks for copies of <strong>certified weight tickets</strong>, one for the gross (full) weight and one for the tare (empty) weight. Military OneSource says the tickets must come from a certified scale and that you need a pair for each trip. A number from U-Haul’s website is not a certified ticket, and the truck on your lot may not match it.</p>
  <p>So weigh the real truck: once empty, with anything it will tow hooked up, then again full. Our <a href="/guides/ppm-weight-tickets/">PPM weight ticket guide</a> covers fuel, passengers, and what has to be printed on each ticket, and the free <a href="/ppm-weigh-checklist/">PPM weigh-day checklist</a> fits on one page.</p>
  <p class="cite">Sources: <a href="https://www.dfas.mil/MilitaryMembers/travelpay/armypcs/dityppmmoves/">DFAS, Personally Procured Moves (PPM)</a> · <a href="https://www.militaryonesource.mil/moving-pcs/plan-to-move/military-pcs-moving-faqs/">Military OneSource, PCS and Moving FAQs</a></p>

  <h2>Am I overloaded? Weigh it and check</h2>
  <p>You cannot eyeball a full moving truck. Boxes of books and a packed garage add up fast, and the 10-foot truck only has about 2,850 lb of room. The only real answer is a scale.</p>
  <ol>
    <li><strong>Weigh after loading</strong>, with fuel in the tank and anything you are towing hooked up the way you will drive.</li>
    <li><strong>Read the truck’s gross</strong> on the ticket. For a truck alone, compare it with the GVWR above, or better, with the rating on the label inside the driver’s door of your actual truck.</li>
    <li><strong>If you are over</strong>, take something out and reweigh. At a CAT Scale a reweigh of the same vehicle on the same scale within 24 hours is cheaper than a first weigh.</li>
  </ol>
  <p>CAT Scale says its scales weigh vehicles between 2,000 and 200,000 lb, so every U-Haul truck is well within range, even the pickup. CAT lists $15.25 for a first weigh and $5.25 for a reweigh in the U.S. (checked 4 Nov 2026). In California, a weighmaster certificate costs more. Our <a href="/guides/cat-scale-cost/">CAT Scale cost guide</a> explains the reweigh rules and the free Weigh My Truck app, and <a href="/how-to-weigh-an-rv/">how CAT’s three platforms work</a> shows where to stop on the scale.</p>
  <p class="cite">Sources: <a href="https://catscale.com/faq/">CAT Scale FAQ (Q12, Q22)</a> · <a href="https://catscale.com/how-to-weigh/">CAT Scale, How To Weigh</a></p>

  <h2>The 26-foot truck and the 26,001 lb line</h2>
  <p>U-Haul rates its 26-foot truck at 25,999 lb gross. FMCSA’s Class B commercial license class starts at single vehicles rated at 26,001 lb or more. That is why the rating matters: stay under it on the scale, not just on paper. If you are unsure what license your trip needs, ask U-Haul or your state licensing office rather than guessing.</p>
  <p class="cite">Source: <a href="https://www.fmcsa.dot.gov/registration/commercial-drivers-license/drivers">FMCSA, Commercial Driver’s License classes</a></p>

  <h2>Where to weigh a U-Haul</h2>
  <p>Use a certified public scale: a CAT Scale at a truck stop or a dedicated public scale house. Highway weigh stations are for enforcement and do not sell tickets. See <a href="/public-scale-vs-weigh-station/">public scale vs highway weigh station</a>. Popular areas for movers:</p>
  <ul>
    <li>California: <a href="/los-angeles/">Los Angeles County</a>, <a href="/orange-county/">Orange County</a>, <a href="/san-diego/">San Diego</a>, <a href="/inland-empire/">Inland Empire</a>, <a href="/sacramento/">Sacramento</a>, <a href="/ppm-dity-southern-california/">PPM scales in Southern California</a></li>
    <li>Arizona, Nevada and New Mexico: <a href="/phoenix/">Phoenix</a>, <a href="/tucson-benson/">Tucson / Benson</a>, <a href="/las-vegas/">Las Vegas</a>, <a href="/albuquerque/">Albuquerque</a></li>
    <li>Texas: <a href="/el-paso-santa-teresa/">El Paso</a>, <a href="/amarillo/">Amarillo</a></li>
    <li>Utah, Idaho and the Northwest: <a href="/springville-salt-lake/">Salt Lake City</a>, <a href="/boise-treasure-valley/">Boise</a>, <a href="/portland-troutdale/">Portland</a>, <a href="/spokane-post-falls/">Spokane</a></li>
  </ul>
  <p>See <a href="/">all WeighHere areas</a>.</p>

  <h2>Frequently asked questions</h2>
""" + faq + """

  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/ppm-weigh-checklist/">Free PPM weigh-day checklist</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
"""


GUIDE_WS_FAQ = [
    ("Do U-Haul trucks have to stop at weigh stations?",
     "It depends on the state. U-Haul says customers moving their own household goods are typically not required to stop because it is not a commercial move, but some states require all trucks to stop. U-Haul's advice is: if in doubt, stop at the weigh station."),
    ("Do U-Haul trucks have to stop at weigh stations in California?",
     "Yes, when the station is open and signed. Caltrans says a rental truck (U-Haul, Ryder, Budget, Enterprise and similar) is a motor truck under California Vehicle Code 410 and must stop, and most scale facilities post signs reading “All Daily Rental/Moving Trucks Must Stop At Scales When Open.” A rental pickup that meets the CVC 471 pickup definition does not necessarily have to stop."),
    ("Does a U-Haul cargo van have to stop at a California weigh station?",
     "Caltrans says it depends on the load and the use, but that a cargo van is technically a motor truck under CVC 410 and therefore required to stop at the scales. If you are unsure, call the CHP Commercial Vehicle Section at (916) 843-3400."),
    ("Do U-Haul trailers have to stop at weigh stations?",
     "U-Haul's trailer FAQ gives the same answer as for trucks: laws vary by state and throughout Canada, customers moving their own household goods normally are not required to stop, some states require all types of trucks to stop, and if in doubt, stop."),
    ("What happens if I drive past a weigh station I was supposed to enter?",
     "In California, Vehicle Code 2813 makes failing or refusing to stop when signs require it a misdemeanor for drivers of commercial vehicles. U-Haul's citations FAQ says the renter is responsible for any citation during the rental, and U-Haul adds a $30 administrative fee to tickets ($15 if paid within seven days)."),
    ("Can I get a PPM weight ticket at a weigh station?",
     "No. Highway weigh stations are enforcement sites run by state police, not ticket counters. For certified empty and full tickets, use a CAT Scale at a truck stop or a public scale house. CAT lists $15.25 for a first weigh and $5.25 for a reweigh in the U.S. (checked 11 Nov 2026)."),
    ("How do I find out the rule for each state on my route?",
     "Check each state's department of transportation or highway patrol site before you go, then follow the signs at each station, which say which vehicles must enter and whether the station is open. Rules can depend on vehicle type, weight rating, and whether the trip is commercial."),
]


def guide_ws_faq_jsonld():
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in GUIDE_WS_FAQ
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def page_guide_uhaul_weigh_stations():
    faq = "\n".join(f"  <h3>{e(q)}</h3>\n  <p>{e(a)}</p>" for q, a in GUIDE_WS_FAQ)
    return """
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Guide · U-Haul · Weigh stations</p>
    <h1>Do U-Haul trucks have to stop at weigh stations?</h1>
    <p class="lede">Usually not for a personal move, according to U-Haul, but it depends on the state, and in California the answer is yes. Here is what U-Haul and Caltrans actually say, how to read the signs, and why a weigh station is the wrong place to get a weight ticket.</p>
  </div>
</section>
<div class="wrap prose">
  <div class="box box-call">
    <p>This is a plain-language summary of official pages, read on 11 Nov 2026. It is not legal advice. Signs at the station and officers’ instructions always win. WeighHere is independent and not affiliated with U-Haul, CAT Scale, Caltrans, or any highway patrol.</p>
  </div>

  <h2>The short answer</h2>
  <ul>
    <li><strong>U-Haul’s answer:</strong> laws vary from state to state and throughout Canada. Customers moving their own household goods are typically not required to stop, because it is not a commercial move. Some states require all trucks to stop. <strong>If in doubt, stop.</strong></li>
    <li><strong>California’s answer:</strong> yes. Caltrans says a rental truck is a “motor truck” and must stop at weigh stations, and most California scales post signs that read “All Daily Rental/Moving Trucks Must Stop At Scales When Open.”</li>
    <li><strong>Everywhere:</strong> read the signs before the exit. They tell you which vehicles must enter and whether the station is open.</li>
  </ul>
  <p class="cite">Sources: <a href="https://www.uhaul.com/FrequentlyAskedQuestions/">U-Haul, General Questions</a> · <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans, Weigh-Stations (Enforcement Facilities)</a></p>

  <h2>Why a U-Haul can be treated like a truck</h2>
  <p>U-Haul’s citations FAQ explains the gray area. In general, it says, its trucks are not commercial vehicles when an individual uses them now and then to move personal property, not for pay and not for a business. But it also warns that “some jurisdictions may define vehicles as commercial based solely on the weight or type of vehicle, not just its use.” The renter is responsible for any citation during the rental and for watching truck signs: weigh station stops, truck lane and bridge restrictions, and overhead clearance.</p>
  <p>So the same move can be “not commercial” in one state and “a truck that must stop” in the next. The truck’s size matters too. U-Haul’s published gross ratings run from 6,800 lb for the pickup to 25,999 lb for the 26-foot truck; see <a href="/guides/uhaul-truck-weight/">every U-Haul truck’s empty weight and GVWR</a>.</p>
  <p class="cite">Source: <a href="https://www.uhaul.com/FrequentlyAskedQuestions/Tolls-And-Citations/">U-Haul, Tolls and Citations FAQ</a></p>

  <h2>California: what Caltrans says, vehicle by vehicle</h2>
  <p>California’s weigh stations are officially Commercial Vehicle Enforcement Facilities, run by the California Highway Patrol (CHP), not Caltrans. Caltrans still publishes a page on who must stop, because so many people ask. It rests on three parts of the California Vehicle Code (CVC):</p>
  <ul>
    <li><strong>CVC 2813:</strong> every driver of a commercial vehicle must stop where CHP is inspecting and signs require it. Failing or refusing to stop is a misdemeanor.</li>
    <li><strong>CVC 410:</strong> a “motor truck” is a vehicle designed, used, or maintained mainly to carry property. A box truck fits.</li>
    <li><strong>CVC 471:</strong> a “pickup truck” has a GVWR under 11,500 lb, an unladen weight under 8,001 lb, and an open box-type bed no longer than 9 feet.</li>
  </ul>
  <table>
    <thead><tr><th>Vehicle</th><th>Caltrans: must it stop?</th></tr></thead>
    <tbody>
      <tr><td>Rental box truck (U-Haul, Ryder, Budget, Enterprise…)</td><td><strong>Yes.</strong> A rental truck is a motor truck under CVC 410.</td></tr>
      <tr><td>Rental flatbed or utility-bed truck</td><td><strong>Yes.</strong></td></tr>
      <tr><td>Pickup that meets CVC 471</td><td><strong>No.</strong> All California weigh stations post “No Pickups.”</td></tr>
      <tr><td>Pickup that misses any CVC 471 test (GVWR, unladen weight, or bed)</td><td><strong>Yes.</strong> It counts as a motor truck.</td></tr>
      <tr><td>Pickup with a camper shell</td><td>No, but it may have to stop under certain conditions; Caltrans says to check with CHP.</td></tr>
      <tr><td>Cargo van</td><td>Depends on the load and use, but Caltrans says it is technically a motor truck and required to stop.</td></tr>
    </tbody>
  </table>
  <p>For a U-Haul move in California that means the 10-, 15-, 20- and 26-foot trucks should expect to pull in when a scale is open. The cargo van is a judgment call that Caltrans leans toward “stop.” U-Haul lists its pickup at a 6,800 lb GVWR and 4,474 lb empty, under the first two CVC 471 limits; the bed has to qualify too. If you are not sure, Caltrans points you to the CHP Commercial Vehicle Section at (916) 843-3400, or to the weigh station itself.</p>
  <p>Caltrans also quotes CVC 260(b): passenger vehicles not used for hire, and housecars (motorhomes), are not commercial vehicles.</p>
  <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans, Weigh-Stations (Enforcement Facilities)</a>. U-Haul pickup figures: <a href="https://www.uhaul.com/Truck-Rentals/Pickup-Truck/">U-Haul pickup truck</a>.</p>

  <h2>Towing a U-Haul trailer</h2>
  <p>U-Haul’s trailer FAQ gives the same rule for its trailers: laws vary by state and throughout Canada, a household move normally does not have to stop, some states require all types of trucks to stop, and if in doubt, stop. Refer to the laws of each state you drive through.</p>
  <p class="cite">Source: <a href="https://www.uhaul.com/FrequentlyAskedQuestions/Trailer-Towing-Rentals/">U-Haul, Trailer Rentals FAQ</a></p>

  <h2>Crossing state lines</h2>
  <p>There is no single national rule. Before a one-way move, look up each state on your route on its department of transportation or highway patrol site. Rules can turn on the vehicle type, its weight rating, its actual weight, and whether the trip is commercial. Then, on the road:</p>
  <ol>
    <li><strong>Watch for the advance sign.</strong> It says whether the station is open and which vehicles must enter.</li>
    <li><strong>If the sign covers your truck, take the exit</strong> and follow the lane markings, lights, and any officer’s directions.</li>
    <li><strong>If you can’t tell, stop.</strong> That is U-Haul’s own advice, and it costs you a few minutes, not a citation.</li>
  </ol>

  <h2>A weigh station won’t give you a weight ticket</h2>
  <p>This is the mix-up we see most. A weigh station checks you; it does not sell you a certified ticket. If you need to know your weight, or you need tickets for a military PPM move, use a public scale:</p>
  <ul>
    <li><strong>CAT Scales at truck stops</strong> take walk-ups with no appointment. CAT lists $15.25 for a first weigh and $5.25 for a reweigh of the same vehicle on the same scale within 24 hours (checked 11 Nov 2026). A California Weighmaster Certificate is $30.50 and $10.50. See <a href="/guides/cat-scale-cost/">how much a CAT Scale costs</a>.</li>
    <li><strong>Dedicated public scale houses</strong> are often the better pick for a light load; CAT’s scales are set to a 2,000 lb threshold (<a href="/cat-2000-lb-minimum/">more on the minimum</a>).</li>
  </ul>
  <p>Weighing before a long drive is also the easiest way to know you are under the truck’s GVWR. Load up, weigh, and if you are over, take something out and reweigh. For a PPM, you need both an empty and a full ticket: our <a href="/guides/ppm-weight-tickets/">PPM weight ticket guide</a> and free <a href="/ppm-weigh-checklist/">weigh-day checklist</a> cover what to print. For the difference in plain terms, read <a href="/public-scale-vs-weigh-station/">public scale vs highway weigh station</a>.</p>
  <p class="cite">Source: <a href="https://catscale.com/faq/">CAT Scale FAQ</a></p>

  <h2>Find a public scale on your route</h2>
  <ul>
    <li>California: <a href="/los-angeles/">Los Angeles County</a>, <a href="/orange-county/">Orange County</a>, <a href="/san-diego/">San Diego</a>, <a href="/inland-empire/">Inland Empire</a>, <a href="/grapevine/">Grapevine / I-5</a>, <a href="/sacramento/">Sacramento</a></li>
    <li>Arizona, Nevada and New Mexico: <a href="/phoenix/">Phoenix</a>, <a href="/kingman/">Kingman / I-40</a>, <a href="/las-vegas/">Las Vegas</a>, <a href="/albuquerque/">Albuquerque</a></li>
    <li>Texas: <a href="/el-paso-santa-teresa/">El Paso</a>, <a href="/amarillo/">Amarillo</a>, <a href="/fort-worth-denton/">Fort Worth / Denton</a>, <a href="/south-dallas-ellis-county/">South Dallas</a>, <a href="/rockwall-terrell-van/">Rockwall / Terrell</a>, <a href="/hillsboro-waco/">Waco</a>, <a href="/corsicana-buffalo-huntsville/">Corsicana / Huntsville</a>, <a href="/temple-belton-jarrell/">Temple / Belton</a>, <a href="/sulphur-springs-texarkana/">Sulphur Springs / Texarkana</a>, <a href="/tyler-winona/">Tyler</a></li>
    <li>Louisiana: <a href="/shreveport-bossier-minden/">Shreveport / Bossier / Minden</a> · <a href="/monroe-rayville-tallulah/">Monroe / Tallulah</a> · <a href="/boyce-opelousas-lafayette/">Boyce / Opelousas / Lafayette</a> · <a href="/lake-charles-vinton-egan/">Lake Charles / Vinton</a> · <a href="/baton-rouge-hammond-slidell/">Baton Rouge / Hammond / Slidell</a></li>
    <li>Mississippi: <a href="/gulfport-biloxi-moss-point/">Gulfport / Biloxi / Moss Point</a> · <a href="/vicksburg-jackson-canton/">Vicksburg / Jackson / Canton</a> · <a href="/meridian-toomsuba-sandersville/">Meridian / Toomsuba / Sandersville</a> · <a href="/olive-branch-new-albany-tupelo/">Olive Branch / New Albany / Tupelo</a> · <a href="/batesville-winona-indianola/">Batesville / Winona / Indianola</a></li>
    <li>Alabama: <a href="/eutaw-tuscaloosa-birmingham/">Eutaw / Tuscaloosa / Birmingham</a> · <a href="/hamilton-winfield-jasper/">Hamilton / Winfield / Jasper</a> · <a href="/moody-lincoln-heflin/">Moody / Lincoln / Heflin</a> · <a href="/cullman-falkville-decatur/">Cullman / Falkville / Decatur</a> · <a href="/clanton-montgomery-shorter/">Clanton / Montgomery / Shorter</a> · <a href="/mobile-theodore-robertsdale/">Mobile / Theodore / Robertsdale</a> · <a href="/ozark-dothan/">Ozark / Dothan</a></li>
    <li>Utah, Idaho and the Northwest: <a href="/springville-salt-lake/">Salt Lake City</a>, <a href="/boise-treasure-valley/">Boise</a>, <a href="/portland-troutdale/">Portland</a>, <a href="/spokane-post-falls/">Spokane</a></li>
  </ul>
  <p>See <a href="/">all WeighHere areas</a>.</p>

  <h2>Frequently asked questions</h2>
""" + faq + """

  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
      <li><a href="/ppm-weigh-checklist/">Free PPM weigh-day checklist</a></li>
    </ul>
  </div>
</div>
</main>
"""


GUIDE_CAT_FAQ = [
    ("How much does a CAT Scale weigh cost?",
     "CAT Scale publishes U.S. pricing of $15.25 for a first weigh and $5.25 for a reweigh. Canadian locations are C$26.00 and C$8.50. Prices were checked on CAT's pages on 21 Oct 2026; confirm at the fuel desk."),
    ("What counts as a CAT Scale reweigh?",
     "CAT's FAQ says the $5.25 reweigh applies when it is the same vehicle (truck and trailer), you present the full-price ticket, you use the same scale, and you come back within 24 hours of the full-price weigh."),
    ("Does a CAT Scale weigh cost more in California?",
     "Only if you need a California Weighmaster Certificate, which CAT says applies when you are paid by weight or registering a vehicle with the California DMV. That certificate is $30.50 for a first weigh and $10.50 for a reweigh. For most loads a California Guaranteed ticket at $15.25 and $5.25 is enough."),
    ("Do I need an appointment to use a CAT Scale?",
     "No. CAT says no appointment is necessary. Pull onto the scale, press the intercom button, give the cashier your information, then pull off and go inside for the ticket."),
    ("Is the Weigh My Truck app free?",
     "Yes. Weigh My Truck's help page says the app is free and CAT charges nothing extra to use it; you pay the normal weigh price. The emailed PDF is certified everywhere except California."),
    ("Can a CAT Scale weigh my car or a small trailer?",
     "Usually not. CAT says its scales are set to a 2,000 lb threshold and asks owners of anything estimated lighter to call its help desk at 1-877-228-7225, ext. 6. A dedicated public scale house is the better choice for light vehicles."),
    ("Can a CAT Scale give me corner or wheel weights?",
     "No. CAT says its scales give axle weights and a gross weight, but not individual wheel or corner weights, and it does not allow that type of weighing."),
    ("What if I lose my CAT Scale ticket?",
     "CAT keeps an electronic record of every ticket for seven years. You can request a copy through the Ticket Copy Request form on catscale.com."),
]


def guide_cat_faq_jsonld():
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in GUIDE_CAT_FAQ
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def page_guide_cat_cost():
    faq = "\n".join(f"  <h3>{e(q)}</h3>\n  <p>{e(a)}</p>" for q, a in GUIDE_CAT_FAQ)
    return """
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Guide · CAT Scale · Prices</p>
    <h1>How much does a CAT Scale cost, and how does it work?</h1>
    <p class="lede">A CAT Scale weigh costs $15.25 in the U.S., and a reweigh within 24 hours costs $5.25. California weighmaster certificates cost more. Here is what you pay, what you get for it, and how to drive on and off without holding up the truckers behind you, all taken from CAT Scale’s own pages.</p>
  </div>
</section>
<div class="wrap prose">
  <div class="box box-call">
    <p>Prices below were read from CAT Scale and Weigh My Truck pages on 21 Oct 2026. CAT can change them, so confirm at the fuel desk before you weigh. WeighHere is independent and not affiliated with CAT Scale Company.</p>
  </div>

  <h2>CAT Scale prices at a glance</h2>
  <table>
    <thead><tr><th>Ticket</th><th>First weigh</th><th>Reweigh</th></tr></thead>
    <tbody>
      <tr><td>Standard CAT ticket, U.S.</td><td>$15.25</td><td>$5.25</td></tr>
      <tr><td>Standard CAT ticket, Canada</td><td>C$26.00</td><td>C$8.50</td></tr>
      <tr><td>California Guaranteed ticket</td><td>$15.25</td><td>$5.25</td></tr>
      <tr><td>California Weighmaster Certificate</td><td>$30.50</td><td>$10.50</td></tr>
    </tbody>
  </table>
  <p>The Weigh My Truck app is free, and CAT says there is no extra charge for weighing through it. You pay the same price per weigh. CAT accepts Visa, Mastercard, Discover, American Express, and PayPal in the app, plus the usual fleet cards.</p>
  <p class="cite">Sources: <a href="https://weighmytruck.com/Help">Weigh My Truck Help/FAQ</a> · <a href="https://catscale.com/contact-us/faq/">CAT Scale FAQ (Q12, Q13, Q21)</a></p>

  <h2>How the reweigh discount works</h2>
  <p>The $5.25 reweigh is the part most people miss. CAT’s FAQ says it applies only when all four of these are true:</p>
  <ul>
    <li>It is the <strong>same vehicle</strong>, meaning the same truck and the same trailer.</li>
    <li>You <strong>present the full-price ticket</strong>, and its number is recorded on the reweigh ticket.</li>
    <li>You use the <strong>same scale</strong> as the full-price weigh.</li>
    <li>You come back <strong>within 24 hours</strong>.</li>
  </ul>
  <p>For a do-it-yourself move, that can mean weighing the empty U-Haul, loading nearby, and coming back to the same truck stop the same day for a cheaper full weigh. Ask the cashier first. If your two weighs have to happen at different scales, or a day apart, plan on two full-price tickets.</p>
  <p>CAT also caps the cost for someone shuffling a load to get legal. After a full-price weigh and two reweighs, $25.75 so far, the on-duty manager may void further reweighs until you are legal, and you pay only for the reweigh that shows you legal. CAT’s example total is $31.00.</p>

  <h2>When California costs more</h2>
  <p>CAT says you need a California Weighmaster Certificate if you are being paid by weight or registering a vehicle with the California DMV. That certificate is $30.50 for a first weigh and $10.50 for a reweigh at the same location within 24 hours. For most other loads, CAT says the California Guaranteed ticket at the standard price will do.</p>
  <p>The Weigh My Truck PDF is certified everywhere except California, because California certificates need information the app does not collect. In California, go inside for the printed certificate. Military movers should read <a href="/ppm-dity-southern-california/">PPM / DITY weight tickets in Southern California</a> before they pay.</p>

  <h2>How a CAT weigh works, step by step</h2>
  <ol>
    <li><strong>Find a CAT Scale.</strong> Most sit behind truck stops such as Pilot, Flying J, Love’s, TA, and Petro. Use a <a href="/">WeighHere area page</a> or the <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a>. No appointment is needed.</li>
    <li><strong>Pull on slowly and stop with every axle on the deck.</strong> A CAT Scale has three platforms. Put the steer axle (front wheels) on platform 1, the drive or rear axle on platform 2, and any trailer, boat, or tow car on platform 3. Platform 1 is the one closest to the intercom sign.</li>
    <li><strong>Press the intercom button</strong> and give the cashier what they ask for. Commercial drivers give a truck number, company, trailer number, and commodity. Everyone else just answers the same fields. CAT’s DITY page lists the usual military answers.</li>
    <li><strong>Pull off and go inside</strong> to pay and pick up the ticket. With the app, the weight appears on your phone and a PDF arrives by email, and two printed copies are held at the fuel desk for one hour.</li>
    <li><strong>Read the ticket before you leave.</strong> CAT says tickets are legal documents and cannot be edited after they print.</li>
  </ol>
  <p class="cite">Sources: <a href="https://catscale.com/how-to-weigh/">CAT Scale, How To Weigh</a> · <a href="https://catscale.com/contact-us/dity-move-tips/">CAT Scale, DITY Move Tips</a></p>

  <h2>What you get for $15.25</h2>
  <ul>
    <li><strong>Axle weights and a gross weight.</strong> You see steer, drive, and trailer weights plus the total. That is enough to compare against your GVWR and axle ratings. See <a href="/how-to-weigh-an-rv/">how to weigh an RV or fifth-wheel at a CAT Scale</a>.</li>
    <li><strong>No corner or wheel weights.</strong> CAT says its scales cannot weigh each corner and it does not allow that type of weighing.</li>
    <li><strong>A certified ticket.</strong> CAT says every CAT Scale is certified in its state and meets government requirements for billing.</li>
    <li><strong>The CAT guarantee.</strong> If a state fines you for being overweight after a CAT Scale showed you legal, CAT says it will check the scale and either reimburse the fine or send a representative to court with you.</li>
    <li><strong>A copy later.</strong> CAT keeps an electronic record of every ticket for seven years and has a ticket copy request form.</li>
  </ul>

  <h2>When a CAT Scale is the wrong scale</h2>
  <p>CAT says its scales are set to a 2,000 lb threshold. A car headed to the DMV, an empty utility trailer, or a small boat trailer may not register. Call CAT’s help desk at 1-877-228-7225, ext. 6, or go to a dedicated public scale house, which often weighs light vehicles and has a licensed weighmaster on site. Our page on <a href="/cat-2000-lb-minimum/">CAT’s 2,000 lb minimum</a> lists Los Angeles County options. Horse owners should also read <a href="/horse-trailer/">weighing a horse trailer</a> before pulling into a busy truck stop.</p>
  <p>A highway weigh station is not a substitute either. Those are enforcement sites, not ticket counters. See <a href="/public-scale-vs-weigh-station/">public scale vs highway weigh station</a>.</p>

  <h2>Find a CAT Scale near you</h2>
  <p>Every WeighHere listing links to its source, and CAT locations are checked against the operator’s own page. Popular areas:</p>
  <ul>
    <li>California: <a href="/los-angeles/">Los Angeles County</a>, <a href="/inland-empire/">Inland Empire</a>, <a href="/san-diego/">San Diego</a>, <a href="/sacramento/">Sacramento</a>, <a href="/fresno/">Fresno</a>, <a href="/bakersfield/">Bakersfield</a></li>
    <li>Arizona and Nevada: <a href="/phoenix/">Phoenix</a>, <a href="/tucson-benson/">Tucson / Benson</a>, <a href="/las-vegas/">Las Vegas</a>, <a href="/reno-sparks/">Reno / Sparks</a></li>
    <li>Utah and Idaho: <a href="/springville-salt-lake/">Springville / Salt Lake City</a>, <a href="/boise-treasure-valley/">Boise / Treasure Valley</a></li>
    <li>Washington and Oregon: <a href="/spokane-post-falls/">Spokane / Post Falls</a>, <a href="/portland-troutdale/">Portland / Troutdale</a>, <a href="/eugene-albany-roseburg/">Eugene / Albany / Roseburg</a>, <a href="/ontario-baker-city/">Ontario / Baker City</a>, <a href="/madras-klamath-falls/">Madras / Klamath Falls</a>, <a href="/biggs-boardman-stanfield/">Biggs / Boardman / Stanfield</a>, <a href="/medford-central-point/">Medford / Central Point</a></li>
  </ul>
  <p>See <a href="/">all WeighHere areas</a>.</p>

  <h2>Frequently asked questions</h2>
""" + faq + """

  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/uhaul-truck-weight/">How much does a U-Haul truck weigh?</a></li>
      <li><a href="/guides/uhaul-weigh-stations/">Do U-Haul trucks have to stop at weigh stations?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel at a CAT Scale</a></li>
      <li><a href="/cat-2000-lb-minimum/">CAT Scale 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
"""


def page_horse():
    return """
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Livestock trailers · call first</p>
    <h1>Horse trailer: CAT vs grain mill vs landfill</h1>
    <p class="lede">You need real numbers — empty trailer, then a travel-day load — because manufacturer dry weight is a starting point, not a plan. CAT will weigh a combination over 2,000 lb. A mill or landfill might. A Pilot parking lot is not a place to unload horses.</p>
  </div>
</section>
<div class="wrap prose">
  <div class="box box-warn">
    <h2>Do not unload horses at a Pilot</h2>
    <p>Truck-stop lots are diesel traffic, dogs, and noise. Equine writers who send people to CAT for payload math are explicit: do the second weigh with horses on board without unhooking, because horses have opinions about truck-stop parking lots. If a scale will not take a loaded horse trailer, leave and call a dedicated house or a mill — do not improvise a hitch in the fuel island.</p>
    <p class="cite">See <a href="https://equineexchangestore.com/blogs/news/know-before-you-tow">Equine Exchange Store, “Know Before You Tow”</a> (payload / CAT / grain-elevator advice, June 2026).</p>
  </div>

  <h2>Three kinds of scale, three kinds of risk</h2>
  <h3>1. CAT Scale (Montebello, Pilot Castaic)</h3>
  <p>Best documented axle/gross weights. 2,000 lb minimum. No corner weights. You stay hooked. Tell the cashier you have a horse trailer so they are not surprised. Livestock policy is not published by CAT on the how-to page — call the 24-hour desk (1-877-228-7225 ext. 6) or the site if you are unsure they will let a loaded stock trailer on the platform. Get a printed ticket in California if you need a weighmaster certificate.</p>
  <h3>2. Dedicated public scale house</h3>
  <p>Certified Scales, Rawlins, Santa Fe Springs, Allstate Logistics. These are the civilian ticket shops. None of the operator pages we checked say “livestock OK.” That field is unknown until you call. Ask: Will you weigh a bumper-pull / gooseneck horse trailer with horses on board? Do we stay on the truck? Is there a safe place to wait that is not the scale deck?</p>
  <h3>3. Grain mill / landfill / quarry</h3>
  <p>CDFA lists Romberg Milling in Paramount, plus rock companies and waste yards. Horse people are sometimes told “use a grain elevator.” That is a maybe: mills and landfills weigh their own traffic. They may refuse a walk-up, refuse live animals, or only weigh during receiving hours. We are not marking any of them livestock-OK. Call, then decide.</p>

  <h2>Call-ahead script</h2>
  <div class="script">
    <p>“Hi — I’m a civilian, not a freight account. I have a [bumper-pull / gooseneck] horse trailer, about [N] feet, estimated [empty / loaded] weight around [X] pounds. I need a certified weighmaster ticket. Can you weigh that combination today? Do I need an account? Can the horses stay on the trailer? Where do I enter, and is there a fee I should know about?”</p>
    <p>If they hesitate: “If you don’t take livestock trailers, that’s fine — can you name a public scale that does?”</p>
  </div>
  <p>Write down the person’s name, the hours they quoted, and whether they said printed certificate. If they cannot promise a ticket, do not drive there with horses.</p>

  <h2>What to weigh, and in what order</h2>
  <ol>
    <li>Empty trailer (or empty truck + trailer) on a quiet day — true empty, not brochure dry weight.</li>
    <li>Travel-day load: horses on, hay, water, tack. Stay hooked. CAT will not give per-corner numbers; pin/tongue weight is a second weigh of the truck or owner math (see <a href="/guides/tongue-weight/">how to check tongue weight</a>).</li>
    <li>Compare truck GVWR, payload (door sticker), trailer GVWR, and GCWR. Close is not fine.</li>
  </ol>
  <p>CAT cannot legally-for-trade a corner weight. Do not try to perch one wheel on a CAT platform.</p>

  <h2>Gear (no fake affiliate links)</h2>
  <p>Weight-distribution hitches, tongue-weight gauges, and portable wheel scales are sold at farm and hitch shops, including Tractor Supply. This guide page carries no affiliate links. Our scale pages include a small Amazon Associates “Towing gear” box of plain Amazon search links, disclosed on <a href="/disclosure.html">Affiliate Disclosure</a>. We are not inventing partner IDs or product IDs.</p>
  <p class="cite">Tractor Supply’s public affiliate program page: <a href="https://www.tractorsupply.com/tsc/cms/policies-information/affiliate-program">tractorsupply.com affiliate program</a></p>
  <p><a href="/los-angeles/">LA County listings</a> · <a href="/cat-2000-lb-minimum/">Under 2,000 lb?</a> · <a href="/guides/where-to-weigh-a-trailer/">Where to get any trailer weighed</a></p>
</div>
</main>
"""



def page_dump():
    landfills = [s for s in STATIONS if s["type"] == "landfill"]
    landfills = sorted(landfills, key=lambda x: (x["county"], x["city"], x["name"]))
    county_label = {
        "los-angeles": "Los Angeles",
        "orange": "Orange",
        "riverside": "Riverside",
        "san-bernardino": "San Bernardino",
        "san-diego": "San Diego",
        "maricopa": "Maricopa",
        "kern": "Kern",
        "fresno": "Fresno",
        "merced": "Merced",
    }
    rows = []
    for s in landfills:
        phone = e(s.get("phone") or "—")
        hours = e(s.get("hours_notes") or "Hours not verified — call.")
        zipc = e(s.get("zip") or "")
        county = e(county_label.get(s["county"], s["county"]))
        src = e(s.get("source_url") or "#")
        src_name = e(s.get("source_name") or "Source")
        rows.append(f"""<tr id="{e(s['id'])}">
  <td><strong>{e(s['name'])}</strong><br>{e(s['address'])}, {e(s['city'])} {zipc}<br><span class="meta-line">{county} County</span></td>
  <td>{phone}</td>
  <td>{hours}</td>
  <td>Call first — dump traffic, not a published ticket shop</td>
  <td><a href="{src}">{src_name}</a></td>
</tr>""")
    table_rows = "\n".join(rows)
    n = len(landfills)
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Dump / landscape trailers · call first</p>
    <h1>Dump trailer &amp; landfill scales</h1>
    <p class="lede">You need a number for dirt, rock, green waste, or a buyer. A dedicated public scale house is usually the ticket shop. CAT will weigh a loaded dump trailer over 2,000 lb at a truck stop. A landfill gate scale weighs dump traffic for disposal fees — that is not the same as a walk-up weighmaster certificate.</p>
  </div>
</section>
<div class="wrap prose">
  <div class="box box-warn">
    <h2>Landfill scale ≠ public ticket shop</h2>
    <p>County and city landfill pages publish gate hours so you can dump. They do <strong>not</strong> advertise selling a civilian weighmaster certificate for a U-Haul, RV, horse trailer, or empty/loaded dump trailer that is not disposing material. We list those gates as call-first. If you only need a certified weight and are not dumping, start with a dedicated house or CAT.</p>
    <p class="cite">Riverside County Waste Resources: <a href="https://rcwaste.org/routine-waste">rcwaste.org/routine-waste</a> · Miramar: <a href="https://www.sandiego.gov/environmental-services/miramar">sandiego.gov Miramar Landfill</a></p>
  </div>

  <p>Weighing a different kind of trailer? See <a href="/guides/where-to-weigh-a-trailer/">where to get a trailer weighed</a>.</p>
  <h2>Three places people try</h2>
  <h3>1. Dedicated public scale house</h3>
  <p>Best first call when you need a California weighmaster certificate and you are not dumping. Certified Scales, Rawlins, Santa Fe Springs, Allstate (NoHo / Poway / Oceanside), Eckert’s San Marcos, Selma, Merced Highway 59, Colton Superior. Ask: Will you weigh a dump trailer / utility trailer with a pickup? Do I need an account? Printed certificate? Fee?</p>
  <h3>2. CAT Scale at a truck stop</h3>
  <p>Loaded dump trailers are usually well over CAT’s 2,000 lb floor. CAT’s how-to page covers truck &amp; boat / trailer positioning (steer on platform 1, drive on 2, trailer on 3). Axle and gross weights, not corner weights. In California, go inside for a <strong>printed</strong> ticket if you need a weighmaster certificate — CAT’s Weigh My Truck PDF is not valid for that in CA. Link the locator; we do not republish CAT’s national file.</p>
  <p class="cite"><a href="https://catscale.com/how-to-weigh/">catscale.com/how-to-weigh</a> · <a href="https://catscale.com/cat-scale-locator/">CAT Scale locator</a></p>
  <h3>3. Landfill / transfer / quarry gate</h3>
  <p>These scales exist to charge by the ton for material going in (or out). CDFA’s public-scales list includes waste yards and rock companies that offer truck-weighing services — many will refuse a walk-up that is not their customer. Quarries and scrap yards are the same bucket. Call first. Do not invent hours, fees, or “they’ll give you a ticket.”</p>

  <h2>Call-ahead script</h2>
  <div class="script">
    <p>“Hi — I’m a civilian with a [size] dump trailer and a [pickup / truck]. I need a certified weighmaster ticket for [empty / loaded / both] weight. I am [dumping material at your facility / not dumping, just need the ticket]. Can you weigh that combination today? Do I need an account? Is there a fee? Do I get a printed certificate?”</p>
    <p>If they hesitate: “If you only weigh disposal traffic, that’s fine — can you point me to a public scale house that sells civilian tickets?”</p>
  </div>

  <h2>What to weigh</h2>
  <ol>
    <li>Empty trailer (or truck + empty trailer) on a quiet day — true empty, not the brochure weight.</li>
    <li>Loaded combination if you need net material weight or payload math. Stay hooked unless the scale tells you otherwise.</li>
    <li>Compare trailer GVWR, truck payload, and tongue weight. Close is not fine for a overloaded axle.</li>
  </ol>
  <p>Empty utility trailers under about 2,000 lb total combination belong at a dedicated house, not CAT.</p>

  <h2 class="section-h" id="landfills">Landfill / waste gates we list ({n})</h2>
  <p class="section-note">Compiled from CDFA waste rows, Riverside County Waste Resources, and City of San Diego Miramar pages. Gate hours below are dump-site hours where published — not a promise of a walk-up weighmaster ticket. Last re-checked {CHECKED_HUMAN} for Riverside County and Miramar.</p>
  <div class="table-wrap">
  <table>
    <caption>Call-first landfill / waste scales — dump traffic</caption>
    <thead>
      <tr><th>Site</th><th>Phone</th><th>Published gate hours</th><th>Ticket?</th><th>Source</th></tr>
    </thead>
    <tbody>
{table_rows}
    </tbody>
  </table>
  </div>

  <h2>County directories</h2>
  <ul>
    <li><a href="/los-angeles/">Los Angeles County</a> — dedicated houses + call-first waste/quarry rows</li>
    <li><a href="/orange-county/">Orange County</a> — CR&amp;R Stanton call-first; nearest walk-up often Santa Fe Springs</li>
    <li><a href="/inland-empire/">Inland Empire</a> — Colton Superior + Riverside County landfill gates</li>
    <li><a href="/san-diego/">San Diego County</a> — Allstate / Eckert’s + Miramar Landfill</li>
    <li><a href="/central-valley/">Central Valley</a> — Selma + Merced houses; landfills omitted until an official page claims public tickets</li>
    <li><a href="/phoenix/">Phoenix metro</a> — CAT only tonight; AZ landfill gates omitted (disposal weigh-ins, not published ticket shops)</li>
  </ul>

  <h2>What we could not verify tonight</h2>
  <ul>
    <li>Whether any Riverside County or Miramar gate will sell a civilian weighmaster certificate without disposing material.</li>
    <li>Fees at those gates for a ticket-only weigh (not published on the pages we checked).</li>
    <li>CDFA Ventura / Santa Barbara / San Joaquin facility grids (still WAF-blocked from this compile host).</li>
    <li>San Bernardino County landfill-hours table as a usable public list (still omitted rather than guessed).</li>
  </ul>
  <p><a href="/horse-trailer/">Horse trailer guide</a> · <a href="/cat-2000-lb-minimum/">Under 2,000 lb?</a> · <a href="/public-scale-vs-weigh-station/">Public scale vs weigh station</a></p>
</div>
</main>
"""


def page_catmin():
    return """
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">CAT Scale rule</p>
    <h1>What CAT Scale’s 2,000 lb minimum means</h1>
    <p class="lede">If the combination is estimated under 2,000 pounds, CAT’s scale is set not to weigh it. Cars, empty utility trailers, motorcycle trailers, and some small boat trailers belong at a dedicated public scale house, not at a Pilot CAT.</p>
  </div>
</section>
<div class="wrap prose">
  <blockquote>Our scales are set to a weight threshold of 2,000 lbs. If your vehicle or combination is estimated to be lighter than 2,000 lbs, please call our 24-Hour Help Desk for assistance. 1-877-CAT-SCALE (228-7225), ext. 6.<cite> — CAT Scale, How To Weigh</cite></blockquote>
  <p>CAT’s FAQ repeats the band: vehicles between 2,000 lb and 200,000 lb. This is not a rude clerk. It is how the platform is set.</p>

  <h2>What usually fails the floor</h2>
  <ul>
    <li>A passenger car or small SUV for a DMV unladen certificate</li>
    <li>An empty 4×6 or 5×8 utility trailer, alone or behind a light truck if the combination still looks light to the scale</li>
    <li>A motorcycle trailer</li>
    <li>A small aluminum boat on a single-axle trailer</li>
    <li>Some camper vans and empty travel trailers that look heavier than they are</li>
  </ul>
  <p>A loaded 26-foot U-Haul, a fifth-wheel, a three-horse gooseneck, or a dump trailer with dirt is usually well over the floor. When in doubt, CAT says call the help desk before you occupy a truck-stop scale.</p>

  <h2>Where to go instead in Los Angeles County</h2>
  <p>Dedicated houses exist specifically for civilians who need a weighmaster certificate:</p>
  <ul>
    <li><a href="/los-angeles/#allstate-logistics-noho">Allstate Logistics, North Hollywood</a> — operator page says cars, motorcycles, trailers, RVs, boats; 70-foot in-ground scale; weekday 8–5; they publish a $25 certified-weight price (confirm).</li>
    <li><a href="/los-angeles/#certified-scales-llc">Certified Scales LLC, Jefferson Blvd</a> — CDFA list; operator site talks DMV and military certificates. Hours not posted on the page we checked. Call.</li>
    <li><a href="/los-angeles/#rawlins-public-scales">Rawlins Public Scales</a> — Mon–Fri 6 a.m.–6 p.m. on the operator site; 65-foot deck.</li>
    <li><a href="/los-angeles/#santa-fe-springs-public-scale">Santa Fe Springs Public Scale</a> — Mon–Fri 8 a.m.–midnight; first come, first served.</li>
  </ul>
  <p>Do not drive to the I-405 Carson CHP weigh station with a Honda and a hope. That is enforcement, not a $25 ticket.</p>
  <p>Above the floor? See <a href="/guides/cat-scale-cost/">how much a CAT Scale costs and how a weigh works</a>.</p>
  <p>Weighing a car or pickup? See <a href="/guides/car-weight-scales/">how to weigh your car or pickup truck</a>, including what the door labels already tell you.</p>
  <p class="cite"><a href="https://catscale.com/how-to-weigh/">catscale.com/how-to-weigh</a> · <a href="https://catscale.com/contact-us/faq/">CAT FAQ Q22 (weight threshold)</a> · <a href="https://amove.com/resource-center/public-scales/">Allstate public scales</a></p>
</div>
</main>
"""


GUIDE_WC_FAQ = [
    ("Where can I get a certified weight certificate near me?",
     "Any certified public scale that issues printed tickets: a dedicated public scale house (California's Division of Measurement Standards keeps a Public Scales Listing) or a CAT Scale at a truck stop. In California, ask for a Weighmaster Certificate by name; CAT sells it at the fuel desk for $30.50 for a first weigh and $10.50 for a reweigh. Highway weigh stations do not sell certificates."),
    ("What is a weighmaster?",
     "Under California Business and Professions Code 12700, a weighmaster is any person who weighs, measures, or counts a commodity and issues a statement of the weight that is used to buy, sell, or charge for a service. Businesses that do this must be licensed by the Division of Measurement Standards of the California Department of Food and Agriculture (CDFA)."),
    ("Do I need a weight certificate to register a vehicle at the California DMV?",
     "Sometimes. DMV says a public weighmaster's certificate may be required for a commercial vehicle with an unladen weight of 10,000 lb or less. It is not required for trailers in the Permanent Trailer Identification (PTI) program, where you state the estimated unladen weight on a Statement of Facts (REG 256), and there are other exceptions. Ask DMV what your vehicle needs before you pay for a weigh."),
    ("How much does a weight certificate cost?",
     "It depends on the scale. CAT Scale lists a California Weighmaster Certificate at $30.50 for a first weigh and $10.50 for a reweigh at the same location within 24 hours, and a standard California Guaranteed ticket at $15.25 and $5.25 (checked 18 Nov 2026). Public scale houses set their own prices, so call first."),
    ("Is a CAT Scale ticket a certified weight ticket?",
     "CAT says all of its scales are certified in the state where they are located and meet government requirements for billing. In California, though, CAT says you need its separate California Weighmaster Certificate if you are paid by weight or registering a vehicle with the DMV. For most other uses a California Guaranteed ticket is enough."),
    ("Can I use a weight certificate from another state for the California DMV?",
     "DMV accepts a weight certificate from Oregon, Nevada, or Arizona when the closest weigh station is in one of those states. A certificate from any other state is acceptable only if the vehicle is not in California at the time of registration."),
    ("What should be printed on a weighmaster certificate?",
     "California law requires the legend WEIGHMASTER CERTIFICATE, the licensed weighmaster's name, a certificate number, the date and location of the weigh, the weighmaster's full signature, the vehicle's identification, the weight or weights determined, and the unit of measure. Check it before you leave: CAT says tickets cannot be changed after they print."),
]


def guide_wc_faq_jsonld():
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in GUIDE_WC_FAQ
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def page_guide_weight_certificate():
    faq = "\n".join(f"  <h3>{e(q)}</h3>\n  <p>{e(a)}</p>" for q, a in GUIDE_WC_FAQ)
    return """
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Guide · Weight certificates · Weighmasters</p>
    <h1>Where to get a certified weight certificate near you</h1>
    <p class="lede">A weight certificate (in California, a <em>weighmaster certificate</em>) is a printed, signed record of what your vehicle weighed on a certified scale. Here is where to get one, what it costs, when the California DMV actually needs one, and what has to be on it, from CDFA, DMV, and CAT Scale’s own pages.</p>
  </div>
</section>
<div class="wrap prose">
  <div class="box box-call">
    <p>This is a plain-language summary of official pages, read on 18 Nov 2026. It is not legal advice. The agency asking for the certificate decides what it will accept, so ask them first. WeighHere is independent and not affiliated with CAT Scale, CDFA, the DMV, or any scale operator.</p>
  </div>

  <h2>The short answer</h2>
  <ul>
    <li><strong>Where:</strong> a certified public scale that prints tickets. That means a dedicated public scale house or a CAT Scale at a truck stop. Not a highway weigh station; those are enforcement sites and do not sell tickets.</li>
    <li><strong>What to ask for in California:</strong> a <strong>Weighmaster Certificate</strong> by name. CAT says you need one if you are paid by weight or registering a vehicle with the California DMV, and it costs $30.50 for a first weigh and $10.50 for a reweigh. For most other loads, CAT’s California Guaranteed ticket ($15.25 and $5.25) is enough.</li>
    <li><strong>Before you go:</strong> ask the agency, base, or buyer exactly what they need. You may not need a weigh at all: California DMV does not require a weight certificate for most trailers.</li>
  </ul>
  <p class="cite">Sources: <a href="https://catscale.com/contact-us/faq/">CAT Scale FAQ, Q3 and Q21</a> (prices checked 18 Nov 2026) · <a href="https://www.cdfa.ca.gov/dms/programs/wm/wm.html">CDFA Weighmaster Enforcement Program</a></p>

  <h2>What a weighmaster is</h2>
  <p>California law defines a weighmaster as any person who, for hire or otherwise, weighs, measures, or counts any commodity and issues a statement of the weight, measure, or count that is used as the basis for buying or selling it or for a service charge (Business and Professions Code 12700). Every business operating as a weighmaster has to be licensed by the Division of Measurement Standards (DMS) of the California Department of Food and Agriculture. DMS also re-weighs vehicles and containers to check the net weights printed on certificates, and inspects businesses that sell in bulk.</p>
  <p>The scale itself has to be checked too. DMS’s rules for weighmasters and deputies say every scale they use must be tested and sealed by the county and kept at zero balance. That is what people usually mean by a “certified scale.”</p>
  <p class="cite">Sources: <a href="https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?article=&amp;chapter=7.&amp;division=5.&amp;lawCode=BPC&amp;part=&amp;title=">California BPC Chapter 7, Weighmasters (12700–12737)</a> · <a href="https://www.cdfa.ca.gov/dms/programs/wm/wm.html">CDFA Weighmaster Enforcement Program</a> · <a href="https://www.cdfa.ca.gov/dms/programs/wm/wmDeputyRequirements.pdf">CDFA Weighmaster/Deputy Requirements (PDF)</a></p>

  <h2>When you actually need a weight certificate</h2>
  <table>
    <thead><tr><th>Situation</th><th>What the official source says</th></tr></thead>
    <tbody>
      <tr><td>Registering a commercial vehicle at the California DMV</td><td>A public weighmaster’s certificate <strong>may be required</strong> for a commercial vehicle with an unladen (empty) weight of 10,000 lb or less, and for new commercial vehicles of 8,001 lb or more sold by California dealers.</td></tr>
      <tr><td>Registering a trailer in California (PTI)</td><td><strong>Not required.</strong> DMV says the owner states the trailer’s unladen weight on a Statement of Facts (REG 256) or the dealer’s REG 397 instead.</td></tr>
      <tr><td>Being paid by weight (scrap, hay, bulk loads)</td><td>CAT says this is when you need the California Weighmaster Certificate rather than its regular ticket.</td></tr>
      <tr><td>Military PPM (DITY) move</td><td>You need certified empty and full weight tickets. See our <a href="/guides/ppm-weight-tickets/">PPM weight ticket guide</a> for what to print.</td></tr>
      <tr><td>Checking you are under GVWR before a trip</td><td>Any certified ticket works; a weighmaster certificate is not needed.</td></tr>
    </tbody>
  </table>
  <p class="cite">Sources: <a href="https://www.dmv.ca.gov/portal/handbook/vehicle-industry-registration-procedures-manual-2/commercial-vehicles/weight-certificate/">DMV 13.145 Weight Certificate</a> · <a href="https://www.dmv.ca.gov/portal/vehicle-registration/new-registration/commercial-vehicle-registration/">DMV Commercial Vehicle Registration</a> · <a href="https://catscale.com/contact-us/faq/">CAT Scale FAQ Q21</a></p>

  <h2>California DMV: when the weigh can be skipped</h2>
  <p>DMV’s registration manual lists cases where a weight certificate is not required or may be waived:</p>
  <ul>
    <li>New commercial vehicles of 8,000 lb or less sold by a California-licensed dealer; the dealer certifies the unladen weight on the REG 397.</li>
    <li>Trailers and semi-trailers in the Permanent Trailer Identification (PTI) program; an estimated unladen weight is required.</li>
    <li>Two- or three-axle motor vehicles of 10,001 lb or more; an estimated unladen weight is required.</li>
    <li>Vehicles previously registered in California when the prior commercial registration shows the unladen weight and number of axles, with a REG 256 saying nothing has changed.</li>
    <li>Nonresident commercial vehicles of 6,000 lb or less, if the out-of-state title or registration shows the empty weight. DMV notes that “Weight” on a Texas title is the empty weight.</li>
  </ul>
  <p>Separately, owners of commercial vehicles with an unladen weight of 6,001 to 10,000 lb (except pickups) fill out a REG 4008 to declare the vehicle’s maximum loaded operating weight. That is a declaration, not a weigh.</p>
  <p class="cite">Sources: <a href="https://www.dmv.ca.gov/portal/handbook/vehicle-industry-registration-procedures-manual-2/commercial-vehicles/weight-exceptions/">DMV 13.150 Weight Exceptions</a> · <a href="https://www.dmv.ca.gov/portal/handbook/vehicle-industry-registration-procedures-manual-2/permanent-trailer-identification-pti/original-registrations/">DMV 14.015 PTI Original Registrations</a> · <a href="https://www.dmv.ca.gov/portal/vehicle-registration/new-registration/commercial-vehicle-registration/">DMV Commercial Vehicle Registration</a></p>

  <h2>What DMV wants on the certificate</h2>
  <p>DMV’s manual says a California weight certificate must show:</p>
  <ol>
    <li>The public weighmaster’s name as it appears on the license (printed, stamped and countersigned by a deputy, or imprinted electronically).</li>
    <li>The vehicle’s license number or VIN.</li>
    <li>The unladen (tare) weight.</li>
    <li>The date and the city where it was signed.</li>
    <li>The weighmaster certification statement referring to Chapter 7, Division 5 of the Business and Professions Code.</li>
  </ol>
  <p>DMV also accepts a private weighmaster certificate under Chapter 7.3, and a weight shown in tons, which the clerk converts to pounds (tons × 2,000). One certificate can cover several identical vehicles submitted together. A certificate from <strong>Oregon, Nevada, or Arizona</strong> is accepted when the closest weigh station is in one of those states; one from any other state only if the vehicle is not in California at the time.</p>
  <p>California law adds that every weighmaster certificate carries the legend “WEIGHMASTER CERTIFICATE,” is numbered consecutively, and shows the weigh location, the weighmaster’s full signature (CDFA says initials are not acceptable), and the unit of measure. Read the ticket before you drive off. CAT says its tickets are legal documents and cannot be edited after they print.</p>
  <p class="cite">Sources: <a href="https://www.dmv.ca.gov/portal/handbook/vehicle-industry-registration-procedures-manual-2/commercial-vehicles/weight-certificate/">DMV 13.145 Weight Certificate</a> · <a href="https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?article=&amp;chapter=7.&amp;division=5.&amp;lawCode=BPC&amp;part=&amp;title=">BPC 12714, 12714.5, 12715</a> · <a href="https://www.cdfa.ca.gov/dms/programs/wm/wmDeputyRequirements.pdf">CDFA Deputy Requirements</a> · <a href="https://catscale.com/contact-us/faq/">CAT FAQ Q1</a></p>

  <h2>How to get one, step by step</h2>
  <ol>
    <li><strong>Ask what is required.</strong> Get the exact wording from DMV, your moving office, or the buyer: empty or loaded, one weigh or two, and whether a California weighmaster certificate is needed.</li>
    <li><strong>Pick the scale.</strong> For a car, a light trailer, or anything under 2,000 lb, use a public scale house; CAT says its scales weigh vehicles between 2,000 and 200,000 lb (<a href="/cat-2000-lb-minimum/">more on the minimum</a>). For heavier rigs a CAT Scale is the walk-up option with no appointment.</li>
    <li><strong>Weigh it the way the paperwork needs.</strong> For DMV that is usually the empty (unladen) weight. For a PPM it is empty and full.</li>
    <li><strong>Ask for the certificate by name</strong> at the desk, give the license plate or VIN, and check every field before you leave. In California, go inside for the printed certificate: CAT and the Weigh My Truck help page say the app’s emailed PDF is certified everywhere except California.</li>
    <li><strong>Keep a copy.</strong> CAT keeps electronic records of its tickets for seven years and takes copy requests online; California weighmasters must keep true copies for four years.</li>
  </ol>
  <p class="cite">Sources: <a href="https://catscale.com/contact-us/faq/">CAT Scale FAQ Q8, Q20, Q22</a> · <a href="https://www.cdfa.ca.gov/dms/programs/wm/wmDeputyRequirements.pdf">CDFA Deputy Requirements (BPC 12716)</a></p>

  <h2>Public scales that print certified tickets</h2>
  <p>CDFA keeps a statewide <a href="https://apps1.cdfa.ca.gov/publicscales/">Public Scales Listing</a>. These dedicated scale houses on WeighHere are listed from that list or the operator’s own site; call to confirm they issue a weighmaster certificate and the price before you drive:</p>
  <ul>
    <li><a href="/los-angeles/#rawlins-public-scales">Rawlins Public Scales</a>, Los Angeles; <a href="/los-angeles/#santa-fe-springs-public-scale">Santa Fe Springs Public Scale</a>; <a href="/los-angeles/#allstate-logistics-noho">Allstate Logistics, North Hollywood</a></li>
    <li><a href="/san-diego/#eckerts-public-scale-san-marcos">Eckert’s public scale, San Marcos</a> and <a href="/san-diego/#allstate-logistics-poway">Allstate Logistics, Poway</a></li>
    <li><a href="/fresno/#selma-certified-public-scale">Selma Certified Public Scale</a>; <a href="/merced/#highway-59-scales-merced">Highway 59 Scales, Merced</a></li>
  </ul>
  <p>CAT Scales by area: <a href="/orange-county/">Orange County</a>, <a href="/inland-empire/">Inland Empire</a>, <a href="/grapevine/">Grapevine / I-5</a>, <a href="/bakersfield/">Bakersfield</a>, <a href="/sacramento/">Sacramento</a>, <a href="/antelope-valley/">Antelope Valley</a>, <a href="/phoenix/">Phoenix</a>, <a href="/las-vegas/">Las Vegas</a>, <a href="/reno-sparks/">Reno</a>, <a href="/portland-troutdale/">Portland</a>, and <a href="/">every WeighHere area</a>.</p>
  <p>Not sure which kind of scale you need? Read <a href="/public-scale-vs-weigh-station/">public scale vs highway weigh station</a> and <a href="/guides/cat-scale-cost/">how much a CAT Scale costs</a>.</p>

  <h2>Frequently asked questions</h2>
""" + faq + """

  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a></li>
      <li><a href="/cat-2000-lb-minimum/">CAT Scale 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
      <li><a href="/ppm-dity-southern-california/">PPM / DITY weight tickets in Southern California</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
    </ul>
  </div>
</div>
</main>
"""


GUIDE_CAR_FAQ = [
    ("Where can I weigh my car near me?",
     "Two walk-up options take most cars and pickups: a dedicated public scale house (the kind on California's CDFA Public Scales Listing) or a CAT Scale at a truck stop. Highway weigh stations are enforcement sites, not places to buy a weight. Landfills, quarries, and recycling yards have scales too, but they weigh material for their own customers and may turn away a walk-up."),
    ("Is there a free truck scale near me?",
     "We could not find an official list of free certified scales, and every scale price we could verify is a paid ticket. The free part of the job is reading your vehicle's labels: the certification label by the driver's door gives GVWR and axle ratings, and the tire placard on the driver's side B-pillar says how much occupants plus cargo may weigh."),
    ("How much does it cost to weigh a car?",
     "It depends on the scale. CAT Scale lists $15.25 for a full-price weigh and $5.25 for a reweigh within 24 hours at the same scale; in California a Weighmaster Certificate is $30.50 and $10.50. Public scale houses set their own fees: Allstate Logistics lists $25 for a certified weight and Eckert's in San Marcos lists $10 for an empty and heavy weight on one ticket (both checked 25 Nov 2026). Call first."),
    ("Can a CAT Scale weigh a car?",
     "CAT says its scales weigh vehicles between 2,000 lb and 200,000 lb and are set to a 2,000 lb threshold. If your vehicle or combination is estimated to be lighter than that, CAT asks you to call its 24-hour Help Desk at 1-877-228-7225, ext. 6, before you weigh. CAT gives axle and gross weights, not individual wheel (corner) weights."),
    ("Where do I find my car's weight without a scale?",
     "Federal rules require a certification label next to the driver's seat (hinge pillar, door-latch post, or door edge) showing the Gross Vehicle Weight Rating and Gross Axle Weight Rating for each axle, and a tire and loading placard on the driver's side B-pillar with the maximum combined weight of occupants and cargo. Curb weight, the empty weight with full fuel, oil and coolant, is usually in the owner's manual or the manufacturer's specs."),
    ("How do I work out my pickup's payload?",
     "Weigh the truck loaded the way you drive it, then compare the scale's gross weight with the GVWR on the door label and each axle weight with its GAWR. For people and cargo, federal owner's-manual rules give the method: take the placard's occupants-and-cargo figure and subtract the weight of the driver and passengers; what is left is what you can carry. Tongue weight from a trailer also counts against it."),
]


def guide_car_faq_jsonld():
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in GUIDE_CAR_FAQ
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def page_guide_car_weight():
    faq = "\n".join(f"  <h3>{e(q)}</h3>\n  <p>{e(a)}</p>" for q, a in GUIDE_CAR_FAQ)
    return """
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Guide · Cars &amp; pickups · Public scales</p>
    <h1>Car weight scales near me: how to weigh your car or pickup truck</h1>
    <p class="lede">Want to know what your car or pickup really weighs, or how much payload you have left before a move or a tow? Here is what the labels on your door already tell you for free, which scales near you will take a passenger vehicle, what a weigh costs, and how to do it, from federal vehicle rules, CAT Scale, and scale operators’ own pages.</p>
  </div>
</section>
<div class="wrap prose">
  <div class="box box-call">
    <p>This is a plain-language summary of official pages, read on 25 Nov 2026. Prices change, so call the scale before you drive. WeighHere is independent and not affiliated with CAT Scale, CDFA, the DMV, NHTSA, or any scale operator.</p>
  </div>

  <h2>The short answer</h2>
  <ul>
    <li><strong>Free first step:</strong> read the two labels by the driver’s door. One gives your <strong>GVWR</strong> (the most the loaded vehicle may weigh) and axle ratings; the other says how much people plus cargo you may carry. That tells you the limits. Only a scale tells you where you are against them.</li>
    <li><strong>Cheapest real weigh:</strong> a dedicated <strong>public scale house</strong>. They set their own prices; two in San Diego County publish $10 and $25.</li>
    <li><strong>Walk-up, no appointment:</strong> a <strong>CAT Scale</strong> at a truck stop, $15.25 for a full weigh and $5.25 for a reweigh within 24 hours. CAT’s floor is 2,000 lb.</li>
    <li><strong>Not here:</strong> highway weigh stations are for enforcement and do not sell you a weight. Landfills and recycling yards weigh their own customers’ loads and may refuse a walk-up.</li>
  </ul>
  <p class="cite">Sources: <a href="https://catscale.com/contact-us/faq/">CAT Scale FAQ, Q12, Q13, Q22</a> (prices checked 25 Nov 2026) · <a href="https://amove.com/resource-center/public-scales/">Allstate Logistics public scales</a> · <a href="https://eckertsmoving.com/services/public-scale/">Eckert’s public scale</a></p>

  <h2>What the labels on your door already tell you</h2>
  <p>You do not need a scale to find your vehicle’s limits. Federal rules put them on the vehicle:</p>
  <ul>
    <li><strong>The certification label</strong> (49 CFR 567.4) is fixed to the hinge pillar, the door-latch post, or the door edge next to the driver’s seat. It lists the <strong>Gross Vehicle Weight Rating (GVWR)</strong> in pounds and a <strong>Gross Axle Weight Rating (GAWR)</strong> for each axle, front to rear. The rule says GVWR can’t be less than the unloaded vehicle weight plus its rated cargo load plus 150 lb for each seating position.</li>
    <li><strong>The tire and loading placard</strong> (49 CFR 571.110) sits on the driver’s side B-pillar. It reads “The combined weight of occupants and cargo should never exceed XXX kilograms or XXX pounds,” along with seating capacity and the recommended cold tire pressures.</li>
    <li><strong>Curb weight</strong> is the weight of the vehicle with standard equipment and a full load of fuel, oil, and coolant (the definition in 49 CFR 571.110). Look for it in your owner’s manual or the manufacturer’s spec sheet.</li>
  </ul>
  <p>The owner’s manual has to show you how to use the placard (49 CFR 575.6): take the occupants-and-cargo number, subtract the weight of the driver and passengers, and what is left is your cargo and luggage capacity. The rule’s own example: with a 1,400 lb figure and five 150 lb passengers, 650 lb is left for cargo. If you tow, some of the trailer’s weight moves onto your vehicle and cuts that number.</p>
  <p>The labels can’t tell you what your car or truck weighs <em>today</em>: with a toolbox, a camper shell, a roof box, a lift kit, a full bed, or the family on board. That is what a scale is for.</p>
  <p class="cite">Sources: <a href="https://www.ecfr.gov/current/title-49/subtitle-B/chapter-V/part-567/section-567.4">49 CFR 567.4 (certification label)</a> · <a href="https://www.ecfr.gov/current/title-49/subtitle-B/chapter-V/part-571/section-571.110">49 CFR 571.110 (tire placard, curb weight)</a> · <a href="https://www.ecfr.gov/current/title-49/subtitle-B/chapter-V/part-575/subpart-A/section-575.6">49 CFR 575.6 (load-limit steps)</a></p>

  <h2>Is there a free truck scale near me?</h2>
  <p>Probably not one you can count on. We could not find an official list of free certified scales, and every price we could verify for a walk-up weigh was a paid ticket. California’s Division of Measurement Standards describes its Public Scales Listing as privately owned facilities that offer truck-weighing services; each sets its own fee. (The listing was offline for maintenance when we checked on 25 Nov 2026; try again later.)</p>
  <p>Places with scales that are not free ticket shops:</p>
  <ul>
    <li><strong>Highway weigh stations</strong> enforce commercial-vehicle rules. You can’t walk in and buy a weight for your car. See <a href="/public-scale-vs-weigh-station/">public scale vs highway weigh station</a>.</li>
    <li><strong>Landfills, transfer stations, quarries, and scrap yards</strong> weigh loads so they can charge for material. Many won’t weigh a walk-up who is not a customer. See <a href="/dump-trailer/">dump trailer &amp; landfill scales</a>.</li>
  </ul>
  <p>So the cheapest honest route is: read the labels for free, then pay for one weigh at the lowest-cost certified scale near you.</p>
  <p class="cite">Sources: <a href="https://apps1.cdfa.ca.gov/publicscales/">CDFA Public Scales Listing</a> · <a href="https://www.cdfa.ca.gov/dms/programs/wm/wm.html">CDFA Weighmaster Enforcement Program</a></p>

  <h2>Where to weigh a car or pickup</h2>
  <table>
    <thead><tr><th>Scale</th><th>Takes cars?</th><th>What it costs</th></tr></thead>
    <tbody>
      <tr><td>Dedicated public scale house</td><td>Usually; some say so outright. Allstate Logistics says its scales take personal vehicles, RVs, trailers, and 18-wheelers.</td><td>Set by each operator. Allstate: $25 certified weight. Eckert’s, San Marcos: $10 for an empty and heavy weight on one ticket.</td></tr>
      <tr><td>CAT Scale at a truck stop</td><td>Yes, from 2,000 lb up. Under that, call CAT’s Help Desk first.</td><td>$15.25 full weigh, $5.25 reweigh (same vehicle, same scale, within 24 hours). California Weighmaster Certificate: $30.50 / $10.50.</td></tr>
      <tr><td>Landfill, quarry, recycling yard</td><td>Their own customers; call first</td><td>Not published as a walk-up ticket</td></tr>
      <tr><td>Highway weigh station</td><td>No ticket for you</td><td>n/a</td></tr>
    </tbody>
  </table>
  <p class="cite">Sources: <a href="https://catscale.com/contact-us/faq/">CAT Scale FAQ, Q12, Q21, Q22</a> · <a href="https://catscale.com/how-to-weigh/">CAT Scale, How To Weigh</a> · <a href="https://amove.com/resource-center/public-scales/">Allstate Logistics public scales</a> · <a href="https://eckertsmoving.com/services/public-scale/">Eckert’s public scale</a> (all read 25 Nov 2026)</p>

  <h2>Weighing a car or pickup at a CAT Scale</h2>
  <p>CAT says its scales are set to a 2,000 lb threshold. If your vehicle or combination is estimated to be lighter, it asks you to call the 24-hour Help Desk at 1-877-CAT-SCALE (228-7225), ext. 6, before you pull on. More on that in <a href="/cat-2000-lb-minimum/">CAT’s 2,000 lb minimum</a>.</p>
  <p>CAT’s scale has three platforms. For a truck and trailer, it says to put the steer axle (front wheels) on platform 1 and the drive or rear axle on platform 2, with the trailer on platform 3. The whole vehicle must be on the scale. You get axle weights and a gross weight. CAT does not weigh individual wheels or corners and does not allow that kind of weighing.</p>
  <p>No appointment is needed. Pull on, press the intercom button on the sign by platform 1, give the cashier your details, then pull off and go inside for the ticket. Check it before you leave: CAT says tickets are legal documents and can’t be changed after they print.</p>
  <p class="cite">Sources: <a href="https://catscale.com/how-to-weigh/">CAT Scale, How To Weigh</a> · <a href="https://catscale.com/contact-us/faq/">CAT Scale FAQ, Q1, Q20, Q22</a></p>

  <h2>How to weigh your car or pickup, step by step</h2>
  <ol>
    <li><strong>Decide what you need.</strong> Just a number for your own peace of mind? Any certified scale will do. A signed certificate for the DMV, a military move, or a buyer? Ask them what must be printed first (see <a href="/guides/weight-certificate/">weight certificates</a> and <a href="/guides/ppm-weight-tickets/">PPM weight tickets</a>).</li>
    <li><strong>Load it the way you drive it.</strong> Passengers, tools, gear, and the trailer if you tow. To compare with the published curb weight, weigh empty with a full tank, since curb weight includes full fuel.</li>
    <li><strong>Weigh.</strong> At a public scale house, follow the attendant. At a CAT Scale, front axle on platform 1, rear axle on platform 2.</li>
    <li><strong>Do the math.</strong> GVWR minus the gross on your ticket is the payload you have left. Compare each axle weight with its GAWR on the door label. If you tow, weigh hooked up and unhooked to find tongue weight; see <a href="/guides/tongue-weight/">how to check tongue weight</a>.</li>
    <li><strong>Keep the ticket.</strong> CAT keeps an electronic record of its tickets for seven years and takes copy requests online.</li>
  </ol>
  <p class="cite">Sources: <a href="https://www.ecfr.gov/current/title-49/subtitle-B/chapter-V/part-567/section-567.4">49 CFR 567.4</a> · <a href="https://www.ecfr.gov/current/title-49/subtitle-B/chapter-V/part-571/section-571.110">49 CFR 571.110</a> · <a href="https://catscale.com/contact-us/faq/">CAT Scale FAQ, Q8</a></p>

  <h2>Pickup owners in California: weight and registration</h2>
  <p>California DMV says pickup trucks can be registered as passenger or commercial vehicles depending on how they are used. For commercial registration, DMV defines a pickup as a commercially used motor truck with a manufacturer’s GVWR under 11,500 lb, an unladen weight under 8,001 lb, and an open box-type bed under nine feet long. Pickups are left out of the REG 4008 declaration that other commercial vehicles of 6,001 to 10,000 lb unladen must file. DMV may ask for a weighmaster certificate for a commercial vehicle with an unladen weight of 10,000 lb or less. Our <a href="/guides/weight-certificate/">weight certificate guide</a> covers when, the exceptions, and what must be on it.</p>
  <p class="cite">Sources: <a href="https://www.dmv.ca.gov/portal/vehicle-registration/new-registration/commercial-vehicle-registration/">California DMV, Commercial Vehicle Registration</a> · <a href="https://www.dmv.ca.gov/portal/handbook/vehicle-industry-registration-procedures-manual-2/commercial-vehicles/weight-certificate/">DMV 13.145 Weight Certificate</a></p>

  <h2>Car-friendly scales on WeighHere</h2>
  <p>Dedicated public scale houses we list (call to confirm hours and price):</p>
  <ul>
    <li><a href="/los-angeles/#allstate-logistics-noho">Allstate Logistics, North Hollywood</a>, <a href="/los-angeles/#rawlins-public-scales">Rawlins Public Scales</a>, and <a href="/los-angeles/#santa-fe-springs-public-scale">Santa Fe Springs Public Scale</a> in Los Angeles County</li>
    <li><a href="/san-diego/#allstate-logistics-poway">Allstate Logistics, Poway</a> and <a href="/san-diego/#eckerts-public-scale-san-marcos">Eckert’s public scale, San Marcos</a> in San Diego County</li>
    <li><a href="/fresno/#selma-certified-public-scale">Selma Certified Public Scale</a> and <a href="/merced/#highway-59-scales-merced">Highway 59 Scales, Merced</a> in the Central Valley</li>
  </ul>
  <p>CAT Scales by area: <a href="/orange-county/">Orange County</a>, <a href="/inland-empire/">Inland Empire</a>, <a href="/sacramento/">Sacramento</a>, <a href="/phoenix/">Phoenix</a>, <a href="/las-vegas/">Las Vegas</a>, <a href="/albuquerque/">Albuquerque</a>, <a href="/south-dallas-ellis-county/">South Dallas</a>, <a href="/fort-worth-denton/">Fort Worth</a>, <a href="/portland-troutdale/">Portland</a>, <a href="/baton-rouge-hammond-slidell/">Baton Rouge</a>, and <a href="/">every WeighHere area</a>. Or use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a>.</p>
  <p>Weighing a rental truck instead? See <a href="/guides/uhaul-truck-weight/">how much a U-Haul truck weighs</a> and <a href="/guides/cat-scale-cost/">how much a CAT Scale costs</a>.</p>

  <h2>Frequently asked questions</h2>
""" + faq + """

  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/where-to-weigh-a-trailer/">Where can I get my trailer weighed?</a></li>
      <li><a href="/cat-2000-lb-minimum/">CAT Scale 2,000 lb minimum</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
      <li><a href="/dump-trailer/">Dump trailer &amp; landfill scales</a></li>
    </ul>
  </div>
</div>
</main>
"""


GUIDE_TRAILER_FAQ = [
    ("Where can I get my trailer weighed near me?",
     "Two walk-up options take most trailers: a CAT Scale at a truck stop, where you weigh hooked to your tow vehicle with no appointment, or a dedicated public scale house. California's Division of Measurement Standards keeps a Public Scales Listing of privately owned facilities that offer truck-weighing services, by county. Landfills, quarries, and recycling yards have scales too, but they weigh their own customers' loads; call before you go. Highway weigh stations do not sell weights."),
    ("How much does it cost to weigh a trailer?",
     "At a CAT Scale, $15.25 for a first weigh and $5.25 for a reweigh at the same scale within 24 hours, per CAT's FAQ (checked 2 Dec 2026). In California, a CAT Weighmaster Certificate is $30.50 and $10.50; CAT says you need one if you are paid by weight or registering a vehicle with the DMV. Public scale houses set their own prices; Eckert's in San Marcos lists $10 for an empty and heavy weight on one ticket."),
    ("Can I weigh a small utility trailer at a CAT Scale?",
     "Usually, if it stays hooked to your truck or SUV. CAT says its scales are set to a 2,000 lb threshold for the vehicle or combination, and asks you to call its 24-hour Help Desk at 1-877-228-7225, ext. 6, if the vehicle or combination is estimated to be lighter than that. A tow vehicle plus trailer is normally well over 2,000 lb."),
    ("How do I find out what my trailer weighs by itself?",
     "Weigh the truck and trailer together, then weigh the tow vehicle alone with the trailer unhooked and parked where you are allowed to leave it. The difference between the two gross weights is the trailer's total weight. The trailer-axle number on platform 3 of a CAT Scale is only what the trailer's own axles carry; the rest is tongue weight resting on your hitch."),
    ("Does my trailer need brakes in California?",
     "California Vehicle Code 26302 requires brakes on at least two wheels for trailers manufactured and first registered after January 1, 1966 with a gross weight of 3,000 lb or more. Section 26303 sets the line at 1,500 lb (exclusive of passengers) for trailer coaches and camp trailers. Section 26304 says required power brakes on a trailer must apply automatically on breakaway. A scale tells you which side of those lines your loaded trailer is on."),
    ("Do I need a weight certificate to register a trailer in California?",
     "Not for most trailers. California DMV registers trailers under the Permanent Trailer Identification (PTI) program, and its commercial registration page says you declare the trailer's unladen weight on a Statement of Facts (REG 256), with no weight certificate. Trailer coaches and park trailers are excluded from PTI and are registered annually."),
]


def guide_trailer_faq_jsonld():
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in GUIDE_TRAILER_FAQ
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def page_guide_trailer_weigh():
    faq = "\n".join(f"  <h3>{e(q)}</h3>\n  <p>{e(a)}</p>" for q, a in GUIDE_TRAILER_FAQ)
    return """
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Guide · Trailers · Public scales</p>
    <h1>Where can I get my trailer weighed? Trailer scales near you</h1>
    <p class="lede">Utility trailer, boat, car hauler, travel trailer, or a load of scrap: here is where you can actually get a trailer weighed, what it costs, how to get the trailer’s own weight instead of the whole rig, and the California brake, license, and registration lines the number is checked against. From CAT Scale, California DMV, CHP, the Vehicle Code, and federal label rules.</p>
  </div>
</section>
<div class="wrap prose">
  <div class="box box-call">
    <p>This is a plain-language summary of official pages, read on 2 Dec 2026. It is not legal advice. Prices change, so call the scale before you drive. WeighHere is independent and not affiliated with CAT Scale, CDFA, the DMV, CHP, or any scale operator.</p>
  </div>

  <h2>The short answer</h2>
  <ul>
    <li><strong>Easiest walk-up:</strong> a <strong>CAT Scale</strong> at a truck stop. Stay hooked to your tow vehicle, no appointment. $15.25 for a first weigh, $5.25 for a reweigh at the same scale within 24 hours.</li>
    <li><strong>Often cheapest:</strong> a dedicated <strong>public scale house</strong>. Each sets its own price; one in San Marcos lists $10 for an empty and heavy weight on one ticket.</li>
    <li><strong>Maybe:</strong> landfills, quarries, and recycling yards weigh their own customers’ loads. Call first.</li>
    <li><strong>No:</strong> a highway “trailer weigh station” is an enforcement site. It won’t sell you a weight.</li>
  </ul>
  <p class="cite">Sources: <a href="https://catscale.com/contact-us/faq/">CAT Scale FAQ, Q12, Q21, Q22</a> (prices checked 2 Dec 2026) · <a href="https://eckertsmoving.com/services/public-scale/">Eckert’s Moving &amp; Storage, public scale</a></p>

  <h2>Where to get a trailer weighed</h2>
  <table>
    <thead><tr><th>Scale</th><th>Trailers?</th><th>What it costs</th></tr></thead>
    <tbody>
      <tr><td>CAT Scale at a truck stop</td><td>Yes, hooked up. CAT’s How To Weigh page has set-ups for truck and trailer, truck and fifth wheel, and truck and boat.</td><td>$15.25 first weigh, $5.25 reweigh. California Weighmaster Certificate: $30.50 / $10.50.</td></tr>
      <tr><td>Dedicated public scale house</td><td>Usually; ask when you call.</td><td>Set by each operator. Eckert’s, San Marcos: $10 empty and heavy on one ticket; axle weights $10.</td></tr>
      <tr><td>Landfill, quarry, recycling yard</td><td>Their own customers; call first</td><td>Not published as a walk-up weigh</td></tr>
      <tr><td>Highway weigh station</td><td>Not for a ticket</td><td>n/a</td></tr>
    </tbody>
  </table>
  <p>In California, the Division of Measurement Standards (part of CDFA) keeps a <a href="https://apps1.cdfa.ca.gov/publicscales/">Public Scales Listing</a>: privately owned facilities that offer truck-weighing services, sorted by county. California requires every business operating as a weighmaster, one that weighs and issues weight certificates, to be licensed. Outside California, use <a href="https://catscale.com/cat-scale-locator/">CAT’s locator</a> or the area pages below.</p>
  <p class="cite">Sources: <a href="https://catscale.com/how-to-weigh/">CAT Scale, How To Weigh</a> · <a href="https://catscale.com/contact-us/faq/">CAT Scale FAQ, Q12, Q21</a> · <a href="https://apps1.cdfa.ca.gov/publicscales/">CDFA Public Scales Listing</a> · <a href="https://www.cdfa.ca.gov/dms/programs/wm/wm.html">CDFA Weighmaster Enforcement Program</a> · <a href="https://eckertsmoving.com/services/public-scale/">Eckert’s public scale</a></p>

  <h2>Weighing a trailer at a CAT Scale</h2>
  <p>CAT’s scale has three platforms. For a truck and trailer, CAT says the whole rig must be on the scale, with the steer axle (front wheels) on platform 1 and the drive or rear axle on platform 2. The trailer normally shows up on platform 3. The same goes for a fifth wheel and a boat trailer. You get axle weights and a gross weight; CAT does not weigh individual wheels.</p>
  <p>CAT’s scales are set to a 2,000 lb threshold. That counts the whole vehicle or combination, so a light utility trailer behind a pickup or SUV is normally fine. If your vehicle or combination is estimated to be under 2,000 lb, CAT asks you to call its 24-hour Help Desk at 1-877-CAT-SCALE (228-7225), ext. 6, first. See <a href="/cat-2000-lb-minimum/">CAT’s 2,000 lb minimum</a>.</p>
  <p>No appointment is needed. Pull on, press the intercom button, give your details, then go inside for the ticket. CAT tickets are legal documents and can’t be edited after they print, so check yours before you leave.</p>
  <p class="cite">Sources: <a href="https://catscale.com/how-to-weigh/">CAT Scale, How To Weigh</a> · <a href="https://catscale.com/contact-us/faq/">CAT Scale FAQ, Q1, Q20, Q22</a></p>

  <h2>How to get the trailer’s own weight</h2>
  <p>The platform 3 number is <em>not</em> the whole trailer. It is what the trailer’s own axles carry. The rest of the trailer’s weight rests on your hitch as tongue (or pin) weight and shows up on platforms 1 and 2. To get the full trailer weight:</p>
  <ol>
    <li><strong>Weigh the combination</strong>, loaded the way you tow it.</li>
    <li><strong>Unhook</strong> and park the trailer somewhere you are allowed to leave it.</li>
    <li><strong>Weigh the tow vehicle alone</strong>, with the same people and fuel on board.</li>
    <li><strong>Subtract:</strong> combination gross minus tow vehicle gross = total trailer weight.</li>
  </ol>
  <p>CAT’s $5.25 reweigh is written for the same vehicle on the same scale within 24 hours with the first ticket in hand, so ask the cashier whether your second weigh qualifies. For tongue weight and the hitch ratings, follow our <a href="/guides/tongue-weight/">tongue weight guide</a>.</p>
  <p class="cite">Sources: <a href="https://catscale.com/how-to-weigh/">CAT Scale, How To Weigh</a> · <a href="https://catscale.com/contact-us/faq/">CAT Scale FAQ, Q12</a></p>

  <h2>Read the trailer’s label first</h2>
  <p>Federal rules require trailer makers to fix a certification label on the <strong>forward half of the left side</strong>, readable from outside. It shows the <strong>GVWR</strong> (the most the loaded trailer may weigh), a <strong>GAWR</strong> for each axle, the VIN, and the month and year it was built. Compare your scale numbers with it: total trailer weight against GVWR, and the platform 3 weight against the axle ratings added up.</p>
  <p class="cite">Source: <a href="https://www.ecfr.gov/current/title-49/subtitle-B/chapter-V/part-567/section-567.4">49 CFR 567.4 (c), (d), (g)</a></p>

  <h2>Why the number matters in California</h2>
  <h3>Trailer brakes</h3>
  <ul>
    <li><strong>3,000 lb:</strong> trailers manufactured and first registered after January 1, 1966 with a gross weight of 3,000 lb or more need brakes on at least two wheels (CVC 26302(b)).</li>
    <li><strong>6,000 lb:</strong> trailers with a gross weight of 6,000 lb or more operated at 20 mph or more must have brakes (CVC 26302(a)).</li>
    <li><strong>1,500 lb:</strong> trailer coaches and camp trailers need brakes on at least two wheels at 1,500 lb or more, not counting passengers (CVC 26303).</li>
    <li><strong>Breakaway:</strong> required power brakes on a trailer must apply automatically if it breaks away and hold it for at least 15 minutes (CVC 26304).</li>
  </ul>
  <p>Those are <em>gross</em> weights: the trailer and what is on it. A boat that is well under 3,000 lb on its own can cross that line once the trailer, motor, fuel, and gear are added. Only a scale tells you.</p>
  <p class="cite">Sources: <a href="https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=VEH&amp;sectionNum=26302.">CVC 26302</a> · <a href="https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=VEH&amp;sectionNum=26303.">CVC 26303</a> · <a href="https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=VEH&amp;sectionNum=26304.">CVC 26304</a></p>
  <h3>Your driver’s license</h3>
  <p>California DMV says a Class C license lets you tow a single vehicle with a GVWR of 10,000 lb or less. With a tow vehicle of 4,000 lb or more unladen, it also covers a trailer coach or fifth-wheel travel trailer under 10,000 lb GVWR, and a fifth-wheel between 10,000 and 15,000 lb GVWR with an endorsement, when the towing is not for compensation. Above that you need a noncommercial Class A. CHP’s bulletin on towing licenses says it uses the GVWR or the actual gross weight, whichever is greater, and that a trailer may be weighed to find its actual weight.</p>
  <p class="cite">Sources: <a href="https://www.dmv.ca.gov/portal/driver-licenses-identification-cards/driver-licenses-dl/">California DMV, Driver’s Licenses</a> · <a href="https://www.chp.ca.gov/CommercialVehicleSectionSite/Documents/IB%20California%20Driver%20License%20Requirements%20for%20Towing%20Trailers.pdf">CHP Information Bulletin, California Driver License Requirements for Towing Trailers (PDF)</a></p>
  <h3>Registration</h3>
  <p>California registers most trailers under the Permanent Trailer Identification (PTI) program. DMV says you declare a PTI trailer’s unladen weight on a Statement of Facts (REG 256), <strong>with no weight certificate</strong>. Trailer coaches and park trailers are left out of PTI and registered every year. Don’t pay for a weighmaster certificate for a PTI trailer unless someone asks for one; a plain weigh gives you an honest empty weight to declare. For when DMV <em>does</em> want a certificate, see our <a href="/guides/weight-certificate/">weight certificate guide</a>.</p>
  <p class="cite">Sources: <a href="https://www.dmv.ca.gov/portal/vehicle-registration/new-registration/commercial-vehicle-registration/">California DMV, Commercial Vehicle Registration (How to Register Trailers)</a> · <a href="https://www.dmv.ca.gov/portal/handbook/vehicle-industry-registration-procedures-manual-2/commercial-vehicles/weight-exceptions/">DMV manual 13.150, Weight Exceptions</a></p>

  <h2>“Trailer weigh station near me”: not the place</h2>
  <p>Search maps for “weigh station” and you get state enforcement sites. In California those are the CHP’s Commercial Vehicle Enforcement Facilities. Signs tell you which vehicles must enter when they are open. They check vehicles; they do not sell tickets. If you are towing with a rental truck, read <a href="/guides/uhaul-weigh-stations/">do U-Haul trucks have to stop at weigh stations?</a> For the difference in plain terms, see <a href="/public-scale-vs-weigh-station/">public scale vs highway weigh station</a>.</p>
  <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans, Weigh-Stations (Enforcement Facilities)</a></p>

  <h2>Tips by trailer type</h2>
  <ul>
    <li><strong>Travel trailer:</strong> weigh hooked and unhooked to get tongue weight. See <a href="/guides/tongue-weight/">how to weigh a travel trailer</a>.</li>
    <li><strong>Fifth wheel or motorhome with a toad:</strong> see <a href="/how-to-weigh-an-rv/">how to weigh an RV or fifth-wheel</a>.</li>
    <li><strong>Horse or stock trailer:</strong> ask whether the scale takes live animals before you load. See <a href="/horse-trailer/">weighing a horse trailer</a>.</li>
    <li><strong>Dump, landscape, or scrap load:</strong> a landfill gate weighs disposal traffic, not walk-ups. See <a href="/dump-trailer/">dump trailer &amp; landfill scales</a>.</li>
    <li><strong>Boat, car hauler, or utility trailer:</strong> CAT’s “truck &amp; boat” set-up is the same as any bumper-pull: tow vehicle on 1 and 2, trailer on 3.</li>
    <li><strong>Moving with a trailer for a PPM:</strong> you need certified empty and full tickets. See <a href="/guides/ppm-weight-tickets/">PPM weight tickets</a>.</li>
  </ul>

  <h2>Find a trailer scale near you</h2>
  <p>Dedicated public scale houses we list (call to confirm hours and price):</p>
  <ul>
    <li><a href="/los-angeles/#rawlins-public-scales">Rawlins Public Scales</a>, <a href="/los-angeles/#santa-fe-springs-public-scale">Santa Fe Springs Public Scale</a>, and <a href="/los-angeles/#allstate-logistics-noho">Allstate Logistics, North Hollywood</a> in Los Angeles County</li>
    <li><a href="/san-diego/#eckerts-public-scale-san-marcos">Eckert’s public scale, San Marcos</a> and <a href="/san-diego/#allstate-logistics-poway">Allstate Logistics, Poway</a> in San Diego County</li>
    <li><a href="/fresno/#selma-certified-public-scale">Selma Certified Public Scale</a> and <a href="/merced/#highway-59-scales-merced">Highway 59 Scales, Merced</a> in the Central Valley</li>
  </ul>
  <p>CAT Scales by area: <a href="/inland-empire/">Inland Empire</a>, <a href="/orange-county/">Orange County</a>, <a href="/sacramento/">Sacramento</a>, <a href="/bakersfield/">Bakersfield</a>, <a href="/grapevine/">Grapevine / I-5</a>, <a href="/phoenix/">Phoenix</a>, <a href="/las-vegas/">Las Vegas</a>, <a href="/reno-sparks/">Reno / Sparks</a>, <a href="/springville-salt-lake/">Salt Lake</a>, <a href="/boise-treasure-valley/">Boise</a>, <a href="/portland-troutdale/">Portland</a>, <a href="/fort-worth-denton/">Fort Worth</a>, and <a href="/">every WeighHere area</a>.</p>

  <h2>Frequently asked questions</h2>
""" + faq + """

  <div class="related">
    <h2>Related</h2>
    <ul>
      <li><a href="/guides/tongue-weight/">How to weigh a travel trailer and check tongue weight</a></li>
      <li><a href="/guides/cat-scale-cost/">How much does a CAT Scale cost?</a></li>
      <li><a href="/guides/car-weight-scales/">How to weigh your car or pickup truck</a></li>
      <li><a href="/guides/weight-certificate/">Where to get a certified weight certificate near you</a></li>
      <li><a href="/how-to-weigh-an-rv/">How to weigh an RV or fifth-wheel</a></li>
      <li><a href="/horse-trailer/">Weighing a horse trailer</a></li>
      <li><a href="/dump-trailer/">Dump trailer &amp; landfill scales</a></li>
      <li><a href="/public-scale-vs-weigh-station/">Public scale vs highway weigh station</a></li>
    </ul>
  </div>
</div>
</main>
"""


def page_vs():
    return """
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Not legal advice · California</p>
    <h1>Public scale vs highway weigh station</h1>
    <p class="lede">One sells you a ticket. The other is CHP. Google Maps labels both “truck scale.” That mix-up burns a Saturday and can put a rental truck in an enforcement lane that cannot help you weigh a move.</p>
  </div>
</section>
<div class="wrap prose">
  <div class="box box-warn">
    <p><strong>This is a description of published agency pages, not advice about your citation, your U-Haul, or whether you must stop.</strong> For your vehicle, read Caltrans’ weigh-station page and ask CHP Commercial Vehicle Section, (916) 843-3400, or the facility listed on the Caltrans location PDF.</p>
  </div>

  <h2>Two different machines</h2>
  <p><strong>Public / CAT / dedicated scale house:</strong> a privately owned, licensed-weighmaster scale. You pay. You get a certificate. CDFA lists these for California. CAT operates a national truck-stop network. You go because you need a number for a PPM, a dump load, an RV payload, or a DMV unladen weight.</p>
  <p><strong>Highway weigh station / CVEF:</strong> California’s “Commercial Vehicle Enforcement Facilities,” run by the California Highway Patrol, not Caltrans. Caltrans publishes a primer because people call them by mistake. Signs tell commercial traffic to enter when the station is open. This is not a customer counter. ScaleRegistry lists the I-405N Carson station under “not public — listed so you do not drive to them.”</p>

  <h2>The U-Haul GVWR mix-up</h2>
  <p>Rental box trucks are often in a weight class people do not expect from the word “U-Haul.” Caltrans’ public FAQ says a rental truck (U-Haul, Ryder, Budget, Enterprise, and similar) is a motor truck under CVC 410 and must stop at weigh stations when signs require it, unless it is actually a pickup as defined in CVC 471. Caltrans also notes that most scale facilities post signs like “All Daily Rental/Moving Trucks Must Stop At Scales When Open.”</p>
  <p>That is about <em>enforcement stops when a CHP scale is open</em>. It is not a way to purchase a certified ticket for your PPM or to check whether the load is legal before you see an officer. If you want a ticket, go to a public scale or CAT. If you are approaching an open CHP station, follow the signs and CHP’s instructions — do not treat this directory as a bypass guide.</p>
  <p>Driving a U-Haul across several states? See <a href="/guides/uhaul-weigh-stations/">do U-Haul trucks have to stop at weigh stations</a> for what U-Haul and Caltrans say, vehicle by vehicle.</p>
  <p class="cite">Source: <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">Caltrans, Weigh-Stations (Enforcement Facilities)</a> — CVC 2813, 260, 410, 471 discussion; rental-truck paragraph.</p>

  <h2>When you need a paid ticket</h2>
  <p>Need a signed certificate for the DMV or a sale by weight? See <a href="/guides/weight-certificate/">where to get a certified weight certificate</a>.</p>
  <ul>
    <li>Military PPM / DITY empty and full weights</li>
    <li>DMV unladen / out-of-state truck registration in California</li>
    <li>RV payload, pin weight, axle weights</li>
    <li>Dump, landscape, or boat-trailer weight for your own records or a buyer</li>
  </ul>
  <p>CAT and dedicated houses exist for that. The Carson I-405 facility does not.</p>

  <h2>How to tell them apart on a map</h2>
  <ul>
    <li>CDFA public-scales list and CAT’s black-and-gold sign: ticket.</li>
    <li>Caltrans/CHP “weigh station” / CVEF: enforcement.</li>
    <li>If the pin sits on a freeway shoulder with CHP parking and no cashier booth you can walk up to, it is not WeighHere’s kind of listing.</li>
  </ul>
  <p><a href="/los-angeles/#do-not-go">Carson I-405 — do not go for a ticket</a> · <a href="/los-angeles/">LA public scales</a></p>
  <p>Weighing a rental truck for a military move? See <a href="/guides/ppm-weight-tickets/">how to get PPM weight tickets for a U-Haul move</a>.</p>
</div>
</main>
"""


def page_about():
    la = [s for s in STATIONS if s["county"] == "los-angeles"]
    oc = [s for s in STATIONS if s["county"] == "orange"]
    ie = [s for s in STATIONS if s["county"] in ("riverside", "san-bernardino")]
    sd = [s for s in STATIONS if s["county"] == "san-diego"]
    phx_ids = {"flying-j-611-phoenix", "pilot-459-avondale", "loves-659-tolleson", "loves-328-chandler", "pilot-1399-litchfield-park"}
    phx = [s for s in STATIONS if s["id"] in phx_ids]
    sac_ids = {"pilot-168-dunnigan", "loves-652-williams", "flying-j-617-lodi", "flying-j-1017-lathrop"}
    h99_ids = {"flying-j-618-ripon", "loves-223-ripon", "one9-1361-lodi", "loves-538-lodi"}
    gv_ids = {"flying-j-616-lebec", "loves-441-santa-nella", "loves-807-patterson", "flying-j-1080-patterson"}
    coa_ids = {"blythe-public-scales", "loves-coachella-207", "flying-j-765-thousand-palms", "pilot-307-north-palm-springs", "pilot-1384-mecca", "riv-blythe-landfill"}
    ont_ids = {"superior-scale-house-colton", "ta-ontario-0162", "petro-ontario-0026", "flying-j-1009-mira-loma", "pilot-1326-colton", "flying-j-1177-fontana"}
    imp_ids = {"loves-westmorland-749", "pilot-1132-brawley", "one9-1447-el-centro"}
    av_ids = {"scaleregistry-lancaster-80", "sierra-gas-scale", "pilot-1267-palmdale", "higrade-lancaster"}
    moj_ids = {"pilot-1094-tehachapi", "loves-392-tehachapi", "loves-755-boron", "pilot-200-boron"}
    tul_ids = {"loves-382-tulare", "flying-j-1071-tulare"}
    sal_ids = {"loves-898-salinas", "pilot-237-salinas"}
    wy_ids = {"pilot-137-weed", "ez-trip-1343-yreka"}
    co_ids = {"loves-410-corning", "petro-corning-0309", "pilot-1019-orland"}
    blh_ids = {"ta-buttonwillow-0160", "loves-230-lost-hills"}
    wr_ids = {"ta-wheeler-ridge-0239", "petro-wheeler-ridge-0327"}
    sn_ids = {"ta-santa-nella-0163", "petro-santa-nella-0346", "loves-441-santa-nella"}
    cge_ids = {"loves-265-eloy", "loves-972-eloy"}
    gby_ids = {"loves-296-gila-bend", "pilot-1243-gila-bend", "loves-349-yuma"}
    qe_ids = {"ta-tonopah-0225", "loves-286-quartzsite", "pilot-328-quartzsite", "flying-j-608-ehrenberg"}
    kng_ids = {"loves-970-kingman", "ta-kingman-0094", "flying-j-610-kingman", "petro-kingman-0315"}
    tb_ids = {"pilot-593-tucson", "pilot-1178-tucson", "loves-460-benson", "ta-willcox-0226"}
    fw_ids = {"loves-553-williams", "pilot-180-bellemont", "loves-971-winslow", "flying-j-612-winslow", "ta-holbrook-0246"}
    myr_ids = {"pilot-1175-mayer", "loves-722-mayer"}
    fre_ids = {"selma-certified-public-scale", "ez-trip-1277-huron"}
    mer_ids = {"highway-59-scales-merced", "ta-livingston-0170"}
    bak_ids = {"loves-830-bakersfield", "pilot-613-bakersfield"}
    sac = [s for s in STATIONS if s["id"] in sac_ids]
    h99 = [s for s in STATIONS if s["id"] in h99_ids]
    gv = [s for s in STATIONS if s["id"] in gv_ids]
    coa = [s for s in STATIONS if s["id"] in coa_ids]
    ont = [s for s in STATIONS if s["id"] in ont_ids]
    imp = [s for s in STATIONS if s["id"] in imp_ids]
    av = [s for s in STATIONS if s["id"] in av_ids]
    moj = [s for s in STATIONS if s["id"] in moj_ids]
    tul = [s for s in STATIONS if s["id"] in tul_ids]
    sal = [s for s in STATIONS if s["id"] in sal_ids]
    wy = [s for s in STATIONS if s["id"] in wy_ids]
    co = [s for s in STATIONS if s["id"] in co_ids]
    blh = [s for s in STATIONS if s["id"] in blh_ids]
    wr = [s for s in STATIONS if s["id"] in wr_ids]
    sn = [s for s in STATIONS if s["id"] in sn_ids]
    cge = [s for s in STATIONS if s["id"] in cge_ids]
    gby = [s for s in STATIONS if s["id"] in gby_ids]
    qe = [s for s in STATIONS if s["id"] in qe_ids]
    kng = [s for s in STATIONS if s["id"] in kng_ids]
    tb = [s for s in STATIONS if s["id"] in tb_ids]
    fw = [s for s in STATIONS if s["id"] in fw_ids]
    myr = [s for s in STATIONS if s["id"] in myr_ids]
    fre = [s for s in STATIONS if s["id"] in fre_ids]
    mer = [s for s in STATIONS if s["id"] in mer_ids]
    bak = [s for s in STATIONS if s["id"] in bak_ids]
    cv = [s for s in STATIONS if s["county"] in ("kern", "fresno", "merced")]
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Directory notes</p>
    <h1>About WeighHere</h1>
    <p class="lede">An independent directory of places that will weigh a civilian rig and, when the operator is in the business of it, issue a certified ticket. Not a trucker app. Not CHP. Not CDFA.</p>
  </div>
</section>
<div class="wrap prose">
  <h2>What this is</h2>
  <p>WeighHere lists public and truck-stop scales for people who are not running a CDL for a living: U-Haul and moving trucks, RVs, horse trailers, boat and dump trailers, military PPM/DITY loads. The product is the filter Google does not have — will they weigh <em>this</em> rig, can you walk up, do you get a ticket you can use, and is this actually a cop scale.</p>
  <p>As of {CHECKED_HUMAN} the live geography is Los Angeles County (solid), Orange County (CDFA table, walk-up not verified), Inland Empire (ScaleRegistry Colton, Blythe Public Scales from CDFA Riverside, Love’s/Pilot/Flying J/TA/Petro CAT including Ontario + Mira Loma + Colton + Rialto + Perris + Coachella Valley cluster + I-15 High Desert, Riverside County landfills; CDFA Riverside + San Bernardino grids loaded), Ontario / I-10 West (Superior Colton + TA/Petro Ontario + Flying J Mira Loma + Pilot Colton + Flying J Fontana), Coachella Valley / I-10 (Blythe dedicated + four I-10 CAT stops), Imperial Valley / Hwy 86 (three CAT stops on Love’s/Pilot own pages; CDFA Imperial c=13 WAF-blocked; no ScaleRegistry dedicated Imperial house), Antelope Valley / Palmdale–Lancaster (Pilot #1267 CAT on Pilot’s own page plus ScaleRegistry Lancaster 80′ and Sierra Gas & Scale; Hi-Grade call-first), Mojave / Hwy 58 (four CAT stops Tehachapi–Boron on Pilot/Love’s own pages), San Diego County (Allstate Poway/Oceanside, Eckert’s San Marcos, Pilot Otay Mesa CAT, call-first transfer/landfill rows, San Onofre enforcement; CDFA San Diego c=37 grid not loaded), Phoenix metro / Maricopa (five CAT stops on Pilot/Flying J and Love’s own pages; no ScaleRegistry dedicated house; no AZ CDFA-equivalent facility grid), Casa Grande / Eloy / I-10 (two Love’s CAT stops in Pinal County), Gila Bend / Yuma / I-8 (three CAT stops — Love’s #296, Pilot #1243, Love’s #349), Quartzsite / Ehrenberg / I-10 west (four CAT stops — TA #0225 Tonopah, Love’s #286, Pilot #328 Quartzsite, Flying J #608 Ehrenberg), Kingman / I-40 (four CAT stops — Love’s #970, TA #0094, Flying J #610, Petro #0315), Tucson / Benson / Willcox / I-10 (four CAT stops — Pilot #593, Pilot Express #1178, Love’s #460 Benson, TA #0226 Willcox), Flagstaff / Winslow / Holbrook / I-40 (five CAT stops — Love’s #553 Williams, Pilot #180 Bellemont, Love’s #971 Winslow, Flying J #612 Winslow, TA #0246 Holbrook), Mayer / Cordes Lakes / I-17 (two CAT stops — Pilot #1175 + Love’s #722), Central Valley (Selma + Merced dedicated houses, four Kern CAT stops on Pilot/Love’s own pages; CDFA Kern/Fresno/Merced grids not loaded), Sacramento approaches (four I-5 corridor CAT stops), Grapevine / I-5 mid-CA (four CAT stops Lebec–Patterson), Hwy 99 / Stockton approaches (Flying J #618 + Love’s #223 Ripon, ONE9 #1361 + Love’s #538 Lodi), Madera / Hwy 99 (Love’s #736 + Pilot #365), Tulare / Hwy 99 (Love’s #382 + Flying J #1071), Bakersfield / Hwy 99 (Love’s #830 + Pilot #613), Fresno County (Selma dedicated + EZ Trip #1277 Huron), Merced / Hwy 99 (Highway 59 Scales + TA Livingston #0170), Salinas / US-101 (Love’s #898 + Pilot #237), Weed / Yreka / I-5 far north (Pilot #137 + EZ Trip #1343), Corning / Orland / I-5 mid-north (Love’s #410 + Petro #0309 + Pilot #1019), Buttonwillow / Lost Hills / I-5 (TA #0160 + Love’s #230), Wheeler Ridge / I-5 (TA #0239 + Petro #0327), and Santa Nella / I-5 (TA #0163 + Petro #0346 + Love’s #441). Guide pages include dump-trailer / landfill scales (call-first gate scales vs dedicated ticket shops).</p>

  <h2>Sources</h2>
  <ul>
    <li>California Department of Food and Agriculture, Division of Measurement Standards, public scales listing — county tables for Los Angeles (c=19), Orange (c=30), Riverside (c=33), and San Bernardino (c=36, loaded this compile for TA/Petro Ontario and other SB rows). San Diego (c=37) and some other county URLs may still WAF-block: <a href="https://apps1.cdfa.ca.gov/publicscales/">apps1.cdfa.ca.gov/publicscales</a></li>
    <li>CAT Scale public how-to, FAQ, California Weighmaster Certificate page, and locator (we link the locator; we do not republish CAT’s full national list): <a href="https://catscale.com/how-to-weigh/">how-to-weigh</a>, <a href="https://catscale.com/cat-scale-locator/">locator</a></li>
    <li>Weigh My Truck help page on California PDFs: <a href="https://weighmytruck.com/Help">weighmytruck.com/Help</a></li>
    <li>Operator pages we fetched: Rawlins, Gabriel Container / Santa Fe Springs, Allstate Logistics / amove.com (North Hollywood, Poway, Oceanside), Pilot Flying J Castaic, Otay Mesa (#343), Phoenix Flying J #611, and Avondale #459, publicscales.net, Love’s #374 Barstow, Love’s #207 Coachella, Flying J #765 Thousand Palms, Pilot #307 North Palm Springs, Pilot Dealer #1384 Mecca, Pilot #1328 Rialto, Pilot Dealer #1458 Perris, TA Ontario, Petro Ontario, Flying J #1009 Mira Loma, Pilot #1326 Colton, Love’s #659 Tolleson, Love’s #328 Chandler, Love’s #265 Casa Grande/Eloy, Love’s #972 Eloy, Love’s #296 Gila Bend, Pilot #1243 Gila Bend, Love’s #349 Yuma, TA #0225 Tonopah, Love’s #286 Quartzsite, Pilot #328 Quartzsite, Flying J #608 Ehrenberg, Pilot #1175 Mayer, Love’s #722 Mayer, Love’s #830 Bakersfield, Love’s #230 Lost Hills, Love’s #392 Tehachapi, Pilot #1094 Tehachapi, Love’s #755 Boron, Pilot #200 Boron, Love’s #382 Tulare, Flying J #1071 Tulare, Love’s #898 Salinas, Pilot #237 Salinas, Pilot #137 Weed, EZ Trip #1343 Yreka, Pilot #613 Bakersfield, TA #0160 Buttonwillow, TA #0239 Wheeler Ridge, Petro #0327 Wheeler Ridge, TA #0163 Santa Nella, Petro #0346 Santa Nella, Love’s #441 Santa Nella, EZ Trip #1277 Huron, TA Livingston #0170, Selma Certified Public Scale, Highway 59 Scales (ScaleRegistry), Eckert’s Moving San Marcos public scale, EDCO Station La Mesa, Truck Net Otay</li>
    <li>ScaleRegistry’s public-weighing page, including the Carson I-405 “not public” warning: <a href="https://scaleregistry.com/public-scales.html">scaleregistry.com/public-scales.html</a> (lists Selma and Merced among CA dedicated houses; no San Diego or Phoenix dedicated houses on that page as of this compile)</li>
    <li>Caltrans weigh-station (enforcement) primer and CVEF location list (San Onofre I-5): <a href="https://dot.ca.gov/programs/traffic-operations/cvef/weigh-stations">dot.ca.gov/…/weigh-stations</a></li>
    <li>City of Stanton / CR&amp;R facility hours (office hours, not a ticket promise)</li>
    <li>Riverside County Waste Resources landfill hours: <a href="https://rcwaste.org/routine-waste">rcwaste.org/routine-waste</a></li>
    <li>City of San Diego Miramar Landfill &amp; Greenery: <a href="https://www.sandiego.gov/environmental-services/miramar">sandiego.gov/…/miramar</a></li>
    <li>Arizona Department of Agriculture weighmaster licensing (not a facility list): <a href="https://agriculture.az.gov/weights-measures/licensing/weighmaster">agriculture.az.gov/…/weighmaster</a></li>
    <li>ADOT virtual port / POE enforcement pages (Sacaton I-10, Ehrenberg, San Simon): <a href="https://azdot.gov/mvd/services/enforcement/commercial-vehicle-permits/virtual-port-technology">Virtual Port Technology</a> · <a href="https://azdot.gov/mvd/services/enforcement/port-entry-locations">Port of Entry Locations</a></li>
  </ul>
  <p>We do not scrape Penske’s publicscaleslocator.com, Trucker Path, or AllStays. We do not copy competitor datasets.</p>

  <h2>CDFA accuracy</h2>
  <p>CDFA prints this on every county page: the Division attempts to maintain the highest accuracy of content but makes no claims, promises, or guarantees about the absolute accuracy, completeness, or adequacy of the information provided and expressly disclaims liability for errors and omissions. WeighHere is a compilation of that list plus public operator pages. Plants get sold. Hours rot. A quarry that weighed a dump truck in 2024 may wave you off in 2026.</p>

  <h2>Call ahead</h2>
  <p>Every useful listing still starts with a phone call. We flag industrial CDFA rows as call-first / may refuse walk-ups. We leave livestock and 24-hour as unknown unless a primary source said so. Missing is better than fake.</p>
  <p>Listings in this build: {len(la)} Los Angeles County rows (including one ScaleRegistry extra and one enforcement station), {len(oc)} Orange County CDFA rows, {len(ie)} Inland Empire rows (ScaleRegistry Colton, CDFA Blythe dedicated, Love’s/Pilot/Flying J/TA/Petro CAT including Ontario/Mira Loma/Colton/Rialto/Perris/Coachella Valley, Riverside County landfills), {len(ont)} Ontario / I-10 West corridor rows (Superior Colton + five CAT), {len(coa)} Coachella Valley / I-10 corridor rows (Blythe dedicated + four CAT + Blythe landfill call-first), {len(imp)} Imperial Valley / Hwy 86 corridor rows (three CAT), {len(av)} Antelope Valley corridor rows (two dedicated / walk-up + one CAT + one call-first), {len(moj)} Mojave / Hwy 58 corridor rows (four CAT), {len(sd)} San Diego County rows (three dedicated houses, one Pilot CAT, three call-first, one enforcement), {len(phx)} Phoenix metro / Maricopa rows (five CAT stops), {len(cge)} Casa Grande / Eloy / I-10 corridor rows (two CAT), {len(gby)} Gila Bend / Yuma / I-8 corridor rows (three CAT), {len(qe)} Quartzsite / Ehrenberg / I-10 west corridor rows (four CAT), {len(kng)} Kingman / I-40 corridor rows (four CAT), {len(tb)} Tucson / Benson / Willcox / I-10 corridor rows (four CAT), {len(fw)} Flagstaff / Winslow / Holbrook / I-40 corridor rows (five CAT), {len(myr)} Mayer / Cordes Lakes / I-17 corridor rows (two CAT), {len(sac)} Sacramento-approach rows (four I-5 CAT stops), {len(gv)} Grapevine / I-5 mid-CA rows, {len(h99)} Hwy 99 / Stockton-approach rows (four CAT stops), {len(tul)} Tulare / Hwy 99 corridor rows (two CAT), {len(bak)} Bakersfield / Hwy 99 corridor rows (two CAT), {len(fre)} Fresno County corridor rows (Selma dedicated + one CAT), {len(mer)} Merced / Hwy 99 corridor rows (Highway 59 dedicated + one CAT), {len(sal)} Salinas / US-101 corridor rows (two CAT), {len(wy)} Weed / Yreka / I-5 corridor rows (two CAT), {len(co)} Corning / Orland / I-5 corridor rows (three CAT), {len(blh)} Buttonwillow / Lost Hills / I-5 corridor rows (two CAT), {len(wr)} Wheeler Ridge / I-5 corridor rows (two CAT), {len(sn)} Santa Nella / I-5 corridor rows (three CAT), and {len(cv)} Central Valley rows (Selma + Merced dedicated, Kern CAT). Last compiled {CHECKED_HUMAN}.</p>

  <h2>Affiliate disclosure</h2>
  <p>WeighHere (weighhere.com) participates in the Amazon Services LLC Associates Program. {AMAZON_DISCLOSURE} The only live affiliate links are the Amazon search links in the “Towing gear that helps before you weigh” box near the bottom of each scale page, and each one is marked sponsored. No scale pays to be listed. Other programs (U-Haul via CJ Affiliate, Tractor Supply via Partnerize/Pepperjam, Camping World via FlexOffers) are under consideration only, with no IDs embedded. There is no CAT Scale consumer affiliate program that we found. See <a href="/disclosure.html">full Affiliate Disclosure</a>.</p>

  <h2>Corrections</h2>
  <p>If a house turned you away, changed hours, or will weigh livestock, that is the data this directory is for. A public report form is not shipping in this build. Check the last-checked date on each listing. Nightly additions are documented in ADDING_A_PAGE.md in the source repo.</p>
</div>
</main>
"""


def page_checklist():
    return """
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Free printable · Military move · U-Haul</p>
    <h1>PPM weigh-day checklist</h1>
    <p class="lede">One page to print and keep on the dash: how to get the empty and full weight tickets for a military PPM (formerly DITY) move in a U-Haul or other rental. Every step comes from the official sources listed at the bottom.</p>
    <p class="noprint"><button type="button" onclick="window.print()">Print this page</button> or <a href="/ppm-weigh-checklist/weighhere-ppm-weigh-checklist.pdf">download the PDF</a></p>
  </div>
</section>
<div class="wrap prose checklist">
  <div class="box"><p><strong>Your Transportation Office (TO) owns the rules.</strong> Branch guidance differs. Call them before weigh day, especially about towing a car and where to weigh. This is a summary, not legal or entitlement advice.</p></div>

  <h2>Before weigh day</h2>
  <ul class="checks">
    <li>Confirm with your TO what must be printed on the ticket and whether you can weigh at origin, destination, or both.</li>
    <li>Find a certified scale near pickup and near home. Military OneSource says privately owned truck scales are an accepted place to get tickets. <a href="/">Find a public scale</a>.</li>
    <li>Plan one empty + one full ticket for <strong>every vehicle and every trip</strong> that carries household goods (Fort Hood, NAVSUP).</li>
    <li>Keep every scale receipt. DFAS lists weight-ticket fees as an operating expense.</li>
  </ul>

  <h2>Empty weigh (tare)</h2>
  <ul class="checks">
    <li>Hook up anything the truck will tow on the move. A rental truck and trailer are weighed together, empty and full (Fort Hood).</li>
    <li>Fuel: follow your TO. Fort Hood shows a full tank for both weighs; Navy says full tanks at each weighing, or no fuel added between weighs if empty comes first.</li>
    <li>Everybody out. No passengers in the vehicle on the scale (Navy).</li>
    <li>Weigh before a single box goes in. Have the ticket marked <strong>EMPTY</strong> with the vehicle described.</li>
  </ul>

  <h2>Full weigh (gross)</h2>
  <ul class="checks">
    <li>Same truck, same trailer, same fuel rule, nobody aboard.</li>
    <li>Have the ticket marked <strong>FULL</strong> with the vehicle described.</li>
    <li>Towing your car? Guidance disagrees (Fort Hood: weighed together; Navy: detach first). Ask your TO, then do it the same way both times.</li>
  </ul>

  <h2>At a CAT Scale</h2>
  <ul class="checks">
    <li>No appointment needed. Split the vehicle across platform 1 and 2 (1 is nearest the intercom sign), press the intercom, give your info, pull off, go inside.</li>
    <li>CAT&rsquo;s common military answers: Truck/Tractor # = license plate; Company name = branch; Trailer # = rank; Commodity = name and last four of SSN. Verify with your branch.</li>
    <li>Give the same answers at both weighs.</li>
  </ul>

  <h2>Before you leave the lot</h2>
  <ul class="checks">
    <li>Weighmaster signature is on the ticket (CAT: it should print automatically, but double-check).</li>
    <li>Ticket is legible, unaltered, and identifies the vehicle (NAVSUP). CAT tickets cannot be edited after printing.</li>
    <li>Your name, rank, and last four of SSN are on it (Fort Hood turn-in handout).</li>
    <li>Snap a photo of each ticket and keep the originals with your rental agreement.</li>
  </ul>

  <h2>Turn-in packet (DFAS list)</h2>
  <ul class="checks">
    <li>Orders · DD 1351-2 travel voucher · DD 2278 from the TO · paid rental agreement · registration if you used your own vehicle or trailer · certified empty and full weight tickets.</li>
  </ul>

  <p class="sources"><strong>Sources:</strong> <a href="https://www.dfas.mil/MilitaryMembers/travelpay/armypcs/dityppmmoves/">DFAS, PPM moves</a> · <a href="https://www.militaryonesource.mil/moving-pcs/plan-to-move/military-pcs-moving-faqs/">Military OneSource, PCS FAQs</a> · <a href="https://home.army.mil/hood/9217/7513/9573/how_to_weigh.pdf">Fort Hood, how to weigh (PDF)</a> · <a href="https://home.army.mil/hood/5817/5494/7369/PPM_PACKET_TURN-IN_HANDOUT_AUG_2025.pdf">Fort Hood PPM turn-in handout (PDF)</a> · <a href="https://www.navsup.navy.mil/Portals/65/HHG/Documents/PPM-Handout-V.10.pdf">NAVSUP PPM handout (PDF)</a> · <a href="https://www.navsup.navy.mil/Portals/65/HHG/Documents/PPM/PPM_Checklist_24_Jul_18.pdf">NAVSUP PPM checklist (PDF)</a> · <a href="https://catscale.com/contact-us/dity-move-tips/">CAT Scale, DITY Move Tips</a>. Full explainer: <a href="/guides/ppm-weight-tickets/">How to get PPM weight tickets for a U-Haul move</a>. weighhere.com</p>
</div>
</main>
"""


def page_thanks():
    return """
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">You&rsquo;re on the list</p>
    <h1>Thanks! Here&rsquo;s your checklist</h1>
    <p class="lede"><a href="/ppm-weigh-checklist/"><strong>Open the PPM weigh-day checklist &rarr;</strong></a> Or grab the <a href="/ppm-weigh-checklist/weighhere-ppm-weigh-checklist.pdf">one-page PDF</a>.</p>
    <p>We&rsquo;ll send occasional scale and moving tips. Unsubscribe anytime. Next: <a href="/">find a public scale near you</a>.</p>
  </div>
</section>
</main>
"""


def page_privacy():
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Legal</p>
    <h1>Privacy Policy</h1>
    <p class="lede">Plain terms about what WeighHere collects (not much) and how hosting works.</p>
  </div>
</section>
<div class="wrap prose">
  <h2>Overview</h2>
  <p>WeighHere is an independent directory of public scales. This site does not require accounts, logins, or personal data submission. We do not collect names or payment information. The only personal data we collect is an email address if you choose to join our mailing list (see below).</p>

  <h2 id="email">Email list</h2>
  <p>If you sign up for the free PPM weigh-day checklist, we store the email address you enter using our host&rsquo;s form service (Netlify Forms). We use it only to send occasional scale and moving tips from WeighHere. We do not sell or share it. Every email will include a way to unsubscribe, or you can ask to be removed at any time through our <a href="/contact.html">contact page</a>, and we will delete your address.</p>

  <h2>Analytics</h2>
  <p>WeighHere uses Cloudflare Web Analytics, which is cookieless and collects only aggregate page views and performance data. It does not track individual visitors across sites or sell visitor data. If you block JavaScript or use privacy extensions, the site works fine.</p>

  <h2>Hosting</h2>
  <p>WeighHere is hosted on Netlify and served via Cloudflare for the public domain weighhere.com. Both services process standard web server logs (IP addresses, user agents, requested URLs) as part of delivering pages. Cloudflare's privacy policy: <a href="https://www.cloudflare.com/privacypolicy/">cloudflare.com/privacypolicy</a>. Netlify's privacy policy: <a href="https://www.netlify.com/privacy/">netlify.com/privacy</a>.</p>

  <h2>Cookies</h2>
  <p>WeighHere does not set cookies. Cloudflare and Netlify may set security or performance cookies as part of infrastructure. These are not tracking cookies.</p>

  <h2>Third-party links</h2>
  <p>This site links to Google Maps, operator websites, government databases (CDFA, Caltrans, ADOT), and CAT Scale. Those destinations have their own privacy policies. We do not control their practices.</p>

  <h2>Affiliate links</h2>
  <p>Scale pages include Amazon Associates search links in a marked “Towing gear” box. Clicking one passes WeighHere’s Associates tag to Amazon, and Amazon may set its own cookies under its own privacy policy. That is how affiliate programs work. {AMAZON_DISCLOSURE} See <a href="/disclosure.html">Affiliate Disclosure</a> for full details.</p>

  <h2>Data requests</h2>
  <p>WeighHere has no visitor accounts. The only personal data we hold is the email address of anyone who joins our mailing list; to have yours removed, email <a href="mailto:support@weighhere.com">support@weighhere.com</a> and we will delete it. If you have questions about how a listing was compiled or believe a listing incorrectly references you, contact <a href="/contact.html">support@weighhere.com</a>.</p>

  <h2>Changes</h2>
  <p>This privacy policy may be updated as the site evolves. The last-compiled date ({CHECKED_HUMAN}) reflects the current site build. Material changes will be noted on the <a href="/about.html">About</a> page.</p>
</div>
</main>
"""


def page_contact():
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Get in touch</p>
    <h1>Contact</h1>
    <p class="lede">How to reach the operator of WeighHere for corrections, affiliate inquiries, or data questions.</p>
  </div>
</section>
<div class="wrap prose">
  <h2>Email</h2>
  <p>For corrections to listings, hours updates, new scales, affiliate partnership inquiries, or privacy questions, email:</p>
  <p><strong><a href="mailto:support@weighhere.com">support@weighhere.com</a></strong></p>
  <p>Mention WeighHere or weighhere.com in your subject line so the message routes correctly.</p>

  <h2>What to report</h2>
  <p>Useful corrections: a scale turned you away, hours changed, a house closed, livestock policy verified, a new dedicated public scale opened, a quarry or landfill confirmed they will weigh walk-ups and issue tickets.</p>
  <p>A public report form is not shipping in this build. Email is the channel.</p>

  <h2>Operator</h2>
  <p>WeighHere is compiled and operated by Andy Halvorsen. This is an independent directory, not affiliated with CDFA, CAT Scale, CHP, Caltrans, or any scale operator.</p>

  <h2>Affiliate inquiries</h2>
  <p>If you represent U-Haul, Amazon, Tractor Supply, Camping World, or another service relevant to people weighing civilian rigs, and you want to discuss affiliate partnerships, use the email above. See <a href="/disclosure.html">Affiliate Disclosure</a> for programs under consideration.</p>

  <h2>No phone</h2>
  <p>There is no phone number for WeighHere. The phone numbers on scale listings are for the scale operators, not for this directory. Email is the correct channel.</p>
</div>
</main>
"""


def page_disclosure():
    return f"""
<main id="main">
<section class="page-head">
  <div class="wrap">
    <p class="kicker">Transparency</p>
    <h1>Affiliate Disclosure</h1>
    <p class="lede">{AMAZON_DISCLOSURE} Amazon Associates is the only live affiliate program on WeighHere. Links are marked, and no scale pays to be listed.</p>
  </div>
</section>
<div class="wrap prose">
  <h2>Amazon Associates Program (live)</h2>
  <p>WeighHere (weighhere.com) is a participant in the Amazon Services LLC Associates Program, an affiliate advertising program designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon.com. <strong>{AMAZON_DISCLOSURE}</strong></p>
  <p>Where the links appear: the “Towing gear that helps before you weigh” box near the bottom of each scale page (below the listings). Each link opens an Amazon <em>search</em> for a type of product (tongue weight scale, weight distribution hitch, trailer brake controller, RV/trailer tire pressure monitor, wheel chocks, moving hand truck). We do not pick, test, or rank a specific product, and we do not invent product IDs. Every one of those links is tagged <code>rel="sponsored"</code> and carries the same visible disclosure line linking back to this page.</p>

  <h2>Programs under consideration (not live)</h2>
  <ul>
    <li><strong>U-Haul</strong> via CJ Affiliate (Commission Junction)</li>
    <li><strong>Tractor Supply</strong> via Partnerize/Pepperjam for tongue-weight gauges and farm equipment</li>
    <li><strong>Camping World</strong> via FlexOffers for RV-related products</li>
    <li><strong>PODS</strong> or other moving and storage services if a program becomes available</li>
  </ul>
  <p>No IDs from these programs are embedded as of {CHECKED_HUMAN}. There is no CAT Scale consumer affiliate program that we found. CAT Scale links on this site are not monetized.</p>

  <h2>How affiliate links work</h2>
  <p>An affiliate link passes a referral identifier to the destination site. If you make a purchase after clicking that link, WeighHere may earn a commission. The commission does not increase your cost. The price you pay is the same whether you use an affiliate link or go directly to the site.</p>

  <h2>Editorial independence</h2>
  <p>Listings on WeighHere are compiled from public sources: CDFA county tables, CAT Scale public pages, operator websites, ScaleRegistry, Caltrans, ADOT, and county facility pages. No scale pays to be listed. No affiliate program dictates which scales appear or how they are described.</p>
  <p>If a product type is mentioned in the gear box, it is because it is relevant to towing or weighing a civilian rig, not because an affiliate program demanded it.</p>

  <h2>Marking affiliate links</h2>
  <p>Affiliate links are grouped in one clearly labeled box, preceded by the sentence “{AMAZON_DISCLOSURE}” and a link to this page. FTC guidelines require clear disclosure. WeighHere follows those guidelines.</p>

  <h2>Questions</h2>
  <p>If you have questions about affiliate relationships or believe a link should be disclosed more clearly, contact <a href="/contact.html">support@weighhere.com</a>.</p>

  <h2>No fake IDs</h2>
  <p>We do not invent affiliate IDs, product IDs, or placeholder tracking codes. The Amazon Associates tag on this site is real and disclosed. If a program is “under consideration,” no ID from it is embedded.</p>
</div>
</main>
"""


# ---------------------------------------------------------------------------
# Towing-gear affiliate block (Amazon Associates, tag weighhere-20).
# Injected automatically by write() into every scale-listing page (any page
# written with the LEAFLET map head), so new nightly metro pages inherit it.
# Search links only: never invent ASINs or product IDs.
# ---------------------------------------------------------------------------
AMAZON_TAG = "weighhere-20"
AMAZON_DISCLOSURE = "As an Amazon Associate, WeighHere earns from qualifying purchases."
GEAR_ITEMS = [
    ("Tongue weight scale", "tongue weight scale",
     "Check hitch weight in your driveway before the CAT run; a common target is roughly 10–15% of trailer weight on the ball."),
    ("Weight distribution hitch", "weight distribution hitch",
     "Spreads heavy tongue weight across both axles of the tow vehicle so the front end stays planted on travel and horse trailers."),
    ("Trailer brake controller", "trailer brake controller",
     "Lets you set and trigger electric trailer brakes from the cab — worth having before a loaded trailer meets a long downgrade."),
    ("RV / trailer tire pressure monitor (TPMS)", "rv trailer tire pressure monitoring system",
     "Watches trailer tire pressure and heat while you drive; an underinflated tire on a heavy load is a common blowout."),
    ("Wheel chocks", "wheel chocks trailer",
     "Hold the trailer still while you unhitch, level, or measure tongue weight."),
    ("Moving hand truck / dolly", "moving hand truck dolly",
     "For PPM / DITY movers: load boxes and appliances between your empty and full weigh tickets without a second helper."),
]


def amazon_search_url(query):
    return "https://www.amazon.com/s?k=" + "+".join(query.split()) + "&tag=" + AMAZON_TAG


def gear_block():
    items = "\n".join(
        f'      <li><a href="{amazon_search_url(q)}" rel="sponsored nofollow noopener" target="_blank">{e(name)}</a> — {e(why)}</li>'
        for name, q, why in GEAR_ITEMS
    )
    return f"""
  <aside class="box gear" aria-labelledby="gear-h">
    <h2 id="gear-h">Towing gear that helps before you weigh</h2>
    <p class="gear-disclose"><a href="/disclosure.html">{AMAZON_DISCLOSURE}</a> Links open an Amazon search, not a specific product we tested.</p>
    <ul>
{items}
    </ul>
  </aside>
"""


def with_gear(body):
    """Place the gear block below the listings: just above the Related list,
    or at the end of the prose column if a page has no Related list."""
    block = gear_block()
    marker = '  <div class="related">'
    if marker in body:
        i = body.rindex(marker)
        return body[:i] + block.lstrip("\n") + body[i:]
    end = "</div>\n</main>"
    i = body.rindex(end)
    return body[:i] + block.lstrip("\n") + body[i:]


def write(path: Path, title, desc, current, rel, body, extra_head="", gear=None):
    # Scale-listing pages (written with the Leaflet map head) get the gear block.
    if gear is None:
        gear = LEAFLET in extra_head
    if gear:
        body = with_gear(body)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(header(current, rel, title, desc, extra_head) + body + footer(rel), encoding="utf-8")
    print("wrote", path.relative_to(ROOT))


def main():
    leaflet = LEAFLET
    write(
        ROOT / "index.html",
        "Public scales in Los Angeles County — U-Haul, RV, horse trailer | WeighHere",
        "Dedicated public scale houses, CAT and truck-stop scales, call-first plants, and the I-405 Carson weigh station you should not use for a ticket.",
        "la",
        "",
        la_body(),
        leaflet,
    )
    write(
        ROOT / "los-angeles" / "index.html",
        "Public scales in Los Angeles County — U-Haul, RV, horse trailer | WeighHere",
        "Dedicated public scale houses, CAT and truck-stop scales, call-first plants, and the I-405 Carson weigh station you should not use for a ticket.",
        "la",
        "../",
        la_body(),
        leaflet,
    )
    write(
        ROOT / "orange-county" / "index.html",
        "Orange County public scales | WeighHere",
        "CDFA Orange County public-scale list: seven call-first facilities, no verified dedicated civilian house in-county. Santa Fe Springs is the nearest walk-up we list.",
        "oc",
        "../",
        oc_body(),
        leaflet,
    )
    write(
        ROOT / "inland-empire" / "index.html",
        "Inland Empire public scales — Colton, Ontario, Rialto, Perris, Coachella | WeighHere",
        "Superior Scale House in Colton, Blythe Public Scales (CDFA Riverside), TA/Petro Ontario, Flying J Mira Loma, Pilot Colton, Love’s / Pilot / Flying J CAT across Coachella Valley, Rialto, Perris, Fontana, and I-15 High Desert, plus Riverside County landfill gates. CDFA Riverside + San Bernardino grids loaded.",
        "ie",
        "../",
        ie_body(),
        leaflet,
    )
    write(
        ROOT / "i-15" / "index.html",
        "I-15 / High Desert public scales — Hesperia, Barstow CAT | WeighHere",
        "Four CAT Scales verified on Pilot Flying J and Love’s own pages: Pilot #381 Hesperia and the Barstow Exit 178 cluster (Love’s #374, Flying J #614, Pilot #282). No dedicated house; CDFA grid not loaded.",
        "i15",
        "../",
        i15_body(),
        leaflet,
    )
    write(
        ROOT / "coachella" / "index.html",
        "Coachella Valley / I-10 public scales — Blythe, Thousand Palms, Mecca CAT | WeighHere",
        "Blythe Public Scales (CDFA Riverside) plus Love’s #207, Flying J #765 Thousand Palms, Pilot #307 North Palm Springs, and Pilot Dealer #1384 Mecca CAT Scales on the I-10 Coachella Valley corridor.",
        "coa",
        "../",
        coachella_body(),
        leaflet,
    )
    write(
        ROOT / "ontario" / "index.html",
        "Ontario / I-10 West public scales — TA, Petro, Mira Loma, Colton CAT | WeighHere",
        "Superior Scale House in Colton plus TA Ontario, Petro Ontario, Flying J #1009 Mira Loma, Pilot #1326 Colton, and Flying J #1177 Fontana CAT Scales on the I-10 West Inland Empire corridor.",
        "ont",
        "../",
        ontario_body(),
        leaflet,
    )
    write(
        ROOT / "imperial" / "index.html",
        "Imperial Valley / Hwy 86 public scales — Westmorland, Brawley, El Centro CAT | WeighHere",
        "Three CAT Scales verified on Love’s and Pilot Flying J own pages: Love’s #749 Westmorland, Pilot #1132 Brawley, and ONE9 #1447 El Centro. CDFA Imperial grid blocked; no dedicated house.",
        "imp",
        "../",
        imperial_body(),
        leaflet,
    )
    write(
        ROOT / "antelope-valley" / "index.html",
        "Antelope Valley public scales — Palmdale CAT, Lancaster houses | WeighHere",
        "Pilot #1267 Palmdale CAT Scale plus Lancaster 80′ public scales and Sierra Gas & Scale. Hi-Grade Materials call-first. Pearblossom Hwy / Antelope Valley corridor.",
        "av",
        "../",
        antelope_valley_body(),
        leaflet,
    )
    write(
        ROOT / "mojave" / "index.html",
        "Mojave / Hwy 58 public scales — Tehachapi, Boron CAT | WeighHere",
        "Four CAT Scales verified on Pilot Flying J and Love’s own pages: Pilot #1094 and Love’s #392 Tehachapi, Love’s #755 and Pilot #200 Boron. No dedicated house; CDFA Kern grid not loaded.",
        "moj",
        "../",
        mojave_body(),
        leaflet,
    )
    write(
        ROOT / "san-diego" / "index.html",
        "San Diego County public scales — Poway, Oceanside, San Marcos, Otay Mesa | WeighHere",
        "Allstate Poway and Oceanside, Eckert’s San Marcos, Pilot Otay Mesa CAT Scale, EDCO La Mesa, Miramar Landfill, and San Onofre CHP enforcement. CDFA San Diego grid not loaded.",
        "sd",
        "../",
        sd_body(),
        leaflet,
    )
    write(
        ROOT / "phoenix" / "index.html",
        "Phoenix metro public scales — Pilot, Flying J, Love’s CAT | WeighHere",
        "Four CAT Scales verified on Pilot Flying J and Love’s own pages in Maricopa County. No ScaleRegistry dedicated house; no Arizona CDFA-equivalent facility grid.",
        "phx",
        "../",
        phoenix_body(),
        leaflet,
    )
    write(
        ROOT / "casa-grande-eloy" / "index.html",
        "Casa Grande / Eloy / I-10 public scales — Love’s CAT | WeighHere",
        "Two CAT Scales verified on Love’s own pages at I-10 Exits 200 and 203 in Eloy / Casa Grande (Pinal County). No ScaleRegistry dedicated house; no Arizona CDFA-equivalent facility grid.",
        "cge",
        "../",
        casa_grande_eloy_body(),
        leaflet,
    )
    write(
        ROOT / "gila-bend-yuma" / "index.html",
        "Gila Bend / Yuma / I-8 public scales — Love’s and Pilot CAT | WeighHere",
        "Three CAT Scales verified on Love’s and Pilot Flying J own pages on I-8: Love’s #296 and Pilot #1243 Gila Bend plus Love’s #349 Yuma. No ScaleRegistry dedicated house; no Arizona CDFA-equivalent facility grid.",
        "gby",
        "../",
        gila_bend_yuma_body(),
        leaflet,
    )
    write(
        ROOT / "quartzsite-ehrenberg" / "index.html",
        "Quartzsite / Ehrenberg / I-10 public scales — TA, Love’s, Pilot CAT | WeighHere",
        "Four CAT Scales verified on TA, Love’s, and Pilot Flying J own pages on I-10 west of Phoenix: TA #0225 Tonopah, Love’s #286 and Pilot #328 Quartzsite, Flying J #608 Ehrenberg. No ScaleRegistry dedicated house; no Arizona CDFA-equivalent facility grid.",
        "qe",
        "../",
        quartzsite_ehrenberg_body(),
        leaflet,
    )
    write(
        ROOT / "kingman" / "index.html",
        "Kingman / I-40 public scales — Love’s, TA, Flying J, Petro CAT | WeighHere",
        "Four CAT Scales verified on Love’s, TA, Pilot Flying J, and Petro own pages on I-40 at Kingman: Love’s #970, TA #0094, Flying J #610, and Petro #0315. No ScaleRegistry dedicated house; no Arizona CDFA-equivalent facility grid.",
        "kng",
        "../",
        kingman_i40_body(),
        leaflet,
    )
    write(
        ROOT / "tucson-benson" / "index.html",
        "Tucson / Benson / Willcox / I-10 public scales — Pilot, Love’s, TA CAT | WeighHere",
        "Four CAT Scales verified on Pilot Flying J, Love’s, and TA own pages on I-10 from Tucson to Willcox: Pilot #593, Pilot Express #1178, Love’s #460 Benson, and TA #0226 Willcox. No ScaleRegistry dedicated house; no Arizona CDFA-equivalent facility grid.",
        "tb",
        "../",
        tucson_benson_body(),
        leaflet,
    )
    write(
        ROOT / "flagstaff-winslow" / "index.html",
        "Flagstaff / Winslow / Holbrook / I-40 public scales — Love’s, Pilot, TA CAT | WeighHere",
        "Five CAT Scales verified on Love’s, Pilot Flying J, and TA own pages on I-40 from Williams to Holbrook: Love’s #553 Williams, Pilot #180 Bellemont, Love’s #971 and Flying J #612 Winslow, and TA #0246 Holbrook. No ScaleRegistry dedicated house; no Arizona CDFA-equivalent facility grid.",
        "fw",
        "../",
        flagstaff_winslow_body(),
        leaflet,
    )
    write(
        ROOT / "mayer" / "index.html",
        "Mayer / Cordes Lakes / I-17 public scales — Pilot, Love’s CAT | WeighHere",
        "Two CAT Scales verified on Pilot Flying J and Love’s own pages on I-17 at Mayer / Cordes Lakes: Pilot #1175 (Exit 262) and Love’s #722 (Exit 263). No ScaleRegistry dedicated house; no Arizona CDFA-equivalent facility grid.",
        "myr",
        "../",
        mayer_i17_body(),
        leaflet,
    )
    write(
        ROOT / "white-hills" / "index.html",
        "White Hills / Henderson / US-93 public scales — TA Express CAT | WeighHere",
        "Two CAT Scales verified on TA own pages on the US-93 / I-11 Vegas-approach corridor: TA Express White Hills #0292 (US-93 MM 29) and TA Express Henderson #0969 (I-11 Exit 15A). No ScaleRegistry dedicated house; no Arizona CDFA-equivalent facility grid.",
        "wh",
        "../",
        white_hills_us93_body(),
        leaflet,
    )
    write(
        ROOT / "lake-havasu" / "index.html",
        "Lake Havasu / I-40 Exit 9 public scales — Pilot & Love’s CAT | WeighHere",
        "Two CAT Scales verified on operator own pages at I-40 / AZ-95 Exit 9 north of Lake Havasu City: Pilot #211 and Love’s #386. For boat trailers, RVs, U-Haul and PPM moves. No dedicated walk-up house.",
        "lh",
        "../",
        lake_havasu_i40_body(),
        leaflet,
    )
    write(
        ROOT / "las-vegas" / "index.html",
        "Las Vegas / I-15 public scales — Flying J, TA, Pilot, Petro & Love’s CAT | WeighHere",
        "Five CAT Scales verified on operator own pages along I-15 through Las Vegas: Flying J #513 Primm, TA #0108 Blue Diamond, Pilot #341 Craig Rd, Petro #0331 Speedway, Love’s #340 Apex. For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "lv",
        "../",
        las_vegas_i15_body(),
        leaflet,
    )
    write(
        ROOT / "reno-sparks" / "index.html",
        "Reno / Sparks / Fernley I-80 public scales — TA, Petro, ONE9, Pilot & Flying J CAT | WeighHere",
        "Five CAT Scales verified on operator own pages along I-80 east of Reno: TA #0172 and Petro #0338 Sparks, ONE9 #1359 USA Parkway, Pilot #340 and Flying J #1005 Fernley. For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "rno",
        "../",
        reno_sparks_i80_body(),
        leaflet,
    )
    write(
        ROOT / "elko-winnemucca" / "index.html",
        "Winnemucca / Elko / Wells I-80 public scales — TA, Pilot, Flying J, ONE9 & Petro CAT | WeighHere",
        "Five CAT Scales verified on operator own pages along I-80 in northeastern Nevada: TA #0181 Mill City, Pilot #485 and Flying J #770 Winnemucca, ONE9 #387 Carlin, Petro #0392 Wells. For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "elk",
        "../",
        elko_winnemucca_i80_body(),
        leaflet,
    )
    write(
        ROOT / "st-george-cedar-city" / "index.html",
        "St. George / Cedar City / I-15 public scales — Pilot, Love’s & TA Express CAT | WeighHere",
        "Three CAT Scales verified on operator own pages along I-15 in southwestern Utah: Pilot #775 Saint George, Love’s #335 Cedar City, TA Express Parowan #0186. For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "sgc",
        "../",
        st_george_cedar_city_i15_body(),
        leaflet,
    )
    write(
        ROOT / "fillmore-nephi" / "index.html",
        "Fillmore / Nephi / I-15 public scales — Love’s & Flying J CAT | WeighHere",
        "Two CAT Scales verified on operator own pages along I-15 in mid-Utah: Love’s #835 Fillmore and Flying J #743 Nephi. For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "fn",
        "../",
        fillmore_nephi_i15_body(),
        leaflet,
    )
    write(
        ROOT / "springville-salt-lake" / "index.html",
        "Springville / Salt Lake / I-15 public scales — Love’s, Flying J & TA CAT | WeighHere",
        "Five CAT Scales verified on operator own pages on the Wasatch Front: Love’s #518 Springville, Flying J #746 and Love’s #436 Salt Lake City, Flying J #772 North Salt Lake, TA Tooele #0060. For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "ssl",
        "../",
        springville_salt_lake_i15_body(),
        leaflet,
    )
    write(
        ROOT / "brigham-ogden" / "index.html",
        "Brigham / Ogden / I-15 public scales — Flying J, ONE9 & Love’s CAT | WeighHere",
        "Three CAT Scales verified on operator own pages on northern Utah I-15: Flying J #744 Ogden, ONE9 #294 Ogden, Love’s #686 Brigham City. For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "bo",
        "../",
        brigham_ogden_i15_body(),
        leaflet,
    )
    write(
        ROOT / "mccammon-idaho-falls" / "index.html",
        "McCammon / Idaho Falls / I-15 public scales — Flying J & Love’s CAT | WeighHere",
        "Three CAT Scales verified on operator own pages on eastern Idaho I-15: Flying J #641 McCammon (Exit 47), Flying J #1043 and Love’s #478 Idaho Falls (Exit 113). For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "mif",
        "../",
        mccammon_idaho_falls_i15_body(),
        leaflet,
    )
    write(
        ROOT / "boise-treasure-valley" / "index.html",
        "Boise / Treasure Valley / I-84 public scales — ONE9, Flying J, TA & Pilot CAT | WeighHere",
        "Five CAT Scales verified on operator own pages on southwestern Idaho I-84: ONE9 #1428 and Flying J #638 Caldwell, TA Boise #0167, Pilot #350 Mountain Home, Flying J #640 Jerome. For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "btv",
        "../",
        boise_treasure_valley_i84_body(),
        leaflet,
    )
    write(
        ROOT / "twin-falls-burley" / "index.html",
        "Twin Falls / Burley / I-84 public scales — Love’s & Flying J CAT | WeighHere",
        "Three CAT Scales verified on operator own pages on Idaho’s Magic Valley I-84: Love’s #812 Bliss (Exit 141), Flying J #640 Jerome (Exit 173, US-93 to Twin Falls), Love’s #334 Heyburn (Exit 211, Burley). For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "tfb",
        "../",
        twin_falls_burley_i84_body(),
        leaflet,
    )
    write(
        ROOT / "spokane-post-falls" / "index.html",
        "Spokane / Post Falls / I-90 public scales — Petro, Flying J & Love’s CAT | WeighHere",
        "Four CAT Scales verified on operator own pages on I-90: Petro Spokane #0339 (Exit 272), Broadway Flying J Spokane (Exit 276), Broadway Flying J Spokane Valley (Exit 286), Love’s #301 Post Falls ID (Exit 2). For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "spk",
        "../",
        spokane_post_falls_i90_body(),
        leaflet,
    )
    write(
        ROOT / "moses-lake-ritzville" / "index.html",
        "Moses Lake / Ritzville / I-90 public scales — Love’s CAT | WeighHere",
        "Two CAT Scales verified on Love’s own pages on mid-Washington I-90: Love’s #827 Moses Lake (Exit 174) and Love’s #514 Ritzville (Exit 221). For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "mlr",
        "../",
        moses_lake_ritzville_i90_body(),
        leaflet,
    )
    write(
        ROOT / "pasco-prosser" / "index.html",
        "Pasco / Prosser / Tri-Cities public scales — Love’s CAT | WeighHere",
        "Two CAT Scales verified on Love’s own pages in the Tri-Cities, WA: Love’s #811 Pasco (US-395 Kartchner St) and Love’s #681 Prosser (I-82 Exit 80). For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "tcp",
        "../",
        pasco_prosser_tri_cities_body(),
        leaflet,
    )
    write(
        ROOT / "north-bend-ellensburg" / "index.html",
        "North Bend / Ellensburg / I-90 public scales — TA and Love’s CAT | WeighHere",
        "Two CAT Scales verified on operator pages across Snoqualmie Pass: TA Seattle East in North Bend (I-90 Exit 34) and Love’s #413 Ellensburg (I-90 Exit 106). For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "nbe",
        "../",
        north_bend_ellensburg_i90_body(),
        leaflet,
    )
    write(
        ROOT / "portland-troutdale" / "index.html",
        "Portland / Troutdale / Aurora public scales — TA and Love’s CAT | WeighHere",
        "Three CAT Scales verified on operator pages around Portland, OR: TA Troutdale and Love’s #449 at I-84 Exit 17, TA Aurora at I-5 Exit 278. For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "pdx",
        "../",
        portland_troutdale_aurora_body(),
        leaflet,
    )
    write(
        ROOT / "eugene-albany-roseburg" / "index.html",
        "Albany / Eugene / Roseburg / I-5 public scales — Love’s and TA CAT | WeighHere",
        "Three CAT Scales verified on operator pages on I-5 in Oregon: Love’s #728 Albany (Exit 238), TA Coburg near Eugene (Exit 199) and Love’s #312 Roseburg (Exit 119). For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "ear",
        "../",
        eugene_albany_roseburg_i5_body(),
        leaflet,
    )
    write(
        ROOT / "ontario-baker-city" / "index.html",
        "Ontario / Baker City / I-84 public scales — Love’s CAT in eastern Oregon | WeighHere",
        "Two CAT Scales verified on Love’s own pages on I-84 in eastern Oregon: Love’s #372 Ontario (Exit 374, Idaho line) and Love’s #569 Baker City (Exit 304). For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "obc",
        "../",
        ontario_baker_city_i84_body(),
        leaflet,
    )
    write(
        ROOT / "madras-klamath-falls" / "index.html",
        "Madras / Klamath Falls / US-97 public scales — Love’s CAT in central Oregon | WeighHere",
        "Two CAT Scales verified on Love’s own pages on US-97 in central Oregon: Love’s #795 Madras (Hall Rd exit) and Love’s #823 Klamath Falls (Dan O’Brien Way exit). For U-Haul, PPM, RV and horse trailers. No dedicated walk-up house.",
        "mkf",
        "../",
        madras_klamath_falls_us97_body(),
        leaflet,
    )
    write(
        ROOT / "biggs-boardman-stanfield" / "index.html",
        "Biggs / Boardman / Stanfield / I-84 public scales — CAT on the Columbia River | WeighHere",
        "Three CAT Scales verified on operator pages on I-84 along the Columbia River in Oregon: Pilot #195 Biggs Junction (Exit 104), Love’s #650 Boardman (Exit 159), Pilot #390 Stanfield (Exit 188). For U-Haul, PPM, RV and horse trailers.",
        "bbs",
        "../",
        biggs_boardman_stanfield_i84_body(),
        leaflet,
    )
    write(
        ROOT / "gallup-milan" / "index.html",
        "Gallup / Jamestown / Milan / I-40 public scales — CAT in western New Mexico | WeighHere",
        "Three CAT Scales verified on operator pages on I-40 in western New Mexico: TA Gallup #0008 (Exit 16), Flying J #305 Jamestown (Exit 39), Petro Milan #0313 (Exit 79). For U-Haul, PPM, RV and horse trailers.",
        "gml",
        "../",
        gallup_milan_i40_body(),
        leaflet,
    )
    write(
        ROOT / "albuquerque" / "index.html",
        "Albuquerque public scales — CAT on I-40 and I-25 | WeighHere",
        "Three CAT Scales verified on operator pages in Albuquerque, NM: Flying J #689 (I-40 Exit 153), TA Albuquerque #0081 (I-40 Exit 159A/D) and Pilot #1106 (I-25 Exit 215). For U-Haul, PPM, RV and horse trailers.",
        "abq",
        "../",
        albuquerque_body(),
        leaflet,
    )
    write(
        ROOT / "las-cruces-deming-lordsburg" / "index.html",
        "Las Cruces / Deming / Lordsburg / I-10 public scales — CAT in southern New Mexico | WeighHere",
        "Seven CAT Scales verified on operator pages on I-10 in southern New Mexico: Love’s #259 (Exit 132), Pilot #266 and TA #0014 Las Cruces (Exit 139), Petro Deming #0385 (Exit 68), Pilot #163, Flying J #690 (Exit 24) and Love’s #276 Lordsburg (Exit 20). For U-Haul, PPM, RV and horse trailers.",
        "lcdl",
        "../",
        las_cruces_deming_lordsburg_body(),
        leaflet,
    )
    write(
        ROOT / "el-paso-santa-teresa" / "index.html",
        "El Paso / Anthony / Santa Teresa public scales — CAT on I-10 | WeighHere",
        "Five CAT Scales verified on operators’ own pages around El Paso: Love’s #817 Santa Teresa, Love’s #447 and Pilot #435 Anthony (I-10 Exit 0), Flying J #728 and Petro El Paso (I-10 Exit 37). For U-Haul, PPM, RV and horse trailers.",
        "eps",
        "../",
        el_paso_santa_teresa_body(),
        leaflet,
    )
    write(
        ROOT / "van-horn-fort-stockton-pecos" / "index.html",
        "Van Horn / Fort Stockton / Pecos public scales — CAT on I-10 and I-20 | WeighHere",
        "Six CAT Scales verified on operators’ own pages in Far West Texas: Pilot #209 Van Horn (I-10 Exit 140A), Flying J #553 and Love’s #542 Fort Stockton (Exits 259/261), Pilot #1146, Flying J #736 and Love’s #492 Pecos (I-20). For U-Haul, PPM, RV and horse trailers.",
        "vfp",
        "../",
        van_horn_fort_stockton_pecos_body(),
        leaflet,
    )
    write(
        ROOT / "odessa-midland-big-spring" / "index.html",
        "Odessa / Midland / Big Spring public scales — CAT on I-20 | WeighHere",
        "Eleven CAT Scales verified on operators’ own pages on I-20 in the Permian Basin: Pilot #1205 Monahans (Exit 86), Pilot #1161, Love’s #339 and Flying J #580 Odessa, Pilot #257, Love’s #623, Flying J #1033 and Pilot #1145 Midland, Love’s #976, TA and Pilot #559 Big Spring. For U-Haul, PPM, RV and horse trailers.",
        "omb",
        "../",
        odessa_midland_big_spring_body(),
        leaflet,
    )
    write(
        ROOT / "sweetwater-abilene-cisco" / "index.html",
        "Sweetwater / Abilene / Cisco public scales — CAT on I-20 | WeighHere",
        "Six CAT Scales verified on operators’ own pages on I-20 from Sweetwater through Abilene to Cisco and Ranger: Love’s #475 and TA #0426 Sweetwater (Exit 242), Flying J #738 Tye (Exit 277), Love’s #610 Baird (Exit 307), Flying J Dealer #551 Cisco (Exit 330), Love’s #270 Ranger (Exit 349). For U-Haul, PPM, RV and horse trailers.",
        "sac",
        "../",
        sweetwater_abilene_cisco_body(),
        leaflet,
    )
    write(
        ROOT / "weatherford-fort-worth" / "index.html",
        "Weatherford / Fort Worth west public scales — CAT on I-20 | WeighHere",
        "Three CAT Scales verified on operators’ own pages on I-20 at Weatherford west of Fort Worth: Pilot #206 (Exit 406), Petro #0302 (Exit 409), Love’s #273 (Exit 410). For U-Haul, PPM, RV and horse trailers.",
        "wfw",
        "../",
        weatherford_fort_worth_body(),
        leaflet,
    )
    write(
        ROOT / "fort-worth-denton" / "index.html",
        "Fort Worth / Denton public scales — CAT on I-35W | WeighHere",
        "Four CAT Scales verified on operators’ own pages on I-35W: Love’s #281 Fort Worth (Exit 40), Pilot #434 Alliance (Exit 65), TA #0266 and Love’s #609 Denton (Exit 471). For U-Haul, PPM, RV and horse trailers.",
        "fwd",
        "../",
        fort_worth_denton_body(),
        leaflet,
    )
    write(
        ROOT / "ozark-dothan" / "index.html",
        "Ozark / Dothan public scales — CAT on US-231 in the Wiregrass | WeighHere",
        "Two CAT Scales verified on operators’ own pages in southeast Alabama: Love’s #566 Ozark (US-231 at AL-123) and Flying J #603 Dothan (Ross Clark Circle, US-231 & US-431).",
        "ozd",
        "../",
        ozark_dothan_body(),
        leaflet,
    )
    write(
        ROOT / "mobile-theodore-robertsdale" / "index.html",
        "Mobile / Theodore / Robertsdale / Evergreen public scales — CAT on I-10 / I-65 | WeighHere",
        "Seven CAT Scales verified on operators’ own pages on the Alabama Gulf Coast: Love’s Evergreen, Pilot Satsuma and Love’s Prichard on I-65; TA Grand Bay, Love’s Irvington, Pilot Theodore and TA Robertsdale on I-10.",
        "mtr",
        "../",
        mobile_theodore_robertsdale_body(),
        leaflet,
    )
    write(
        ROOT / "clanton-montgomery-shorter" / "index.html",
        "Clanton / Hope Hull / Montgomery / Shorter public scales — CAT on I-65 / I-85 | WeighHere",
        "Nine CAT Scales verified on operators’ own pages in central and east Alabama: Love’s Clanton, TA Montgomery, Love’s and Flying J Hope Hull on I-65; Love’s and Petro Shorter, Pilot Tuskegee and ONE9 Cusseta on I-85; Love’s Smiths Station.",
        "cms",
        "../",
        clanton_montgomery_shorter_body(),
        leaflet,
    )
    write(
        ROOT / "cullman-falkville-decatur" / "index.html",
        "Cullman / Falkville / Decatur / Tuscumbia public scales — CAT on I-65 / US-72 | WeighHere",
        "Five CAT Scales verified on operators’ own pages in north Alabama: Pilot #1550 and Love’s #877 Cullman, Love’s #381 Falkville and Pilot #441 Decatur on I-65, and Love’s #580 Tuscumbia on US-72A.",
        "cfd",
        "../",
        cullman_falkville_decatur_body(),
        leaflet,
    )
    write(
        ROOT / "moody-lincoln-heflin" / "index.html",
        "Moody / Lincoln / Heflin / Gadsden public scales — CAT on I-20 / I-59 | WeighHere",
        "Five CAT Scales verified on operators’ own pages east of Birmingham, AL: Love’s #530 Moody, Pilot #497 and TA #0532 Lincoln, Love’s #818 Heflin on I-20, and Petro #0352 Gadsden on I-59.",
        "mlh",
        "../",
        moody_lincoln_heflin_body(),
        leaflet,
    )
    write(
        ROOT / "hamilton-winfield-jasper" / "index.html",
        "Hamilton / Winfield / Jasper public scales — CAT on I-22 | WeighHere",
        "Four CAT Scales verified on operators’ own pages on I-22 in northwest Alabama: Love’s #814 Hamilton, Pilot #1452 Winfield, Love’s #466 Jasper and Love’s #1048 Quinton.",
        "hwj",
        "../",
        hamilton_winfield_jasper_body(),
        leaflet,
    )
    write(
        ROOT / "eutaw-tuscaloosa-birmingham" / "index.html",
        "Eutaw / Tuscaloosa / Birmingham public scales — CAT on I-20 / I-59 | WeighHere",
        "Eight CAT Scales verified on operators’ own pages in west Alabama: Love’s #773 Eutaw, Pilot #76, ONE9 #4555 and TA #0016 Tuscaloosa, Petro #0319 and Flying J #601 McCalla, TA Express #0947 and Pilot #602 Birmingham.",
        "etb",
        "../",
        eutaw_tuscaloosa_birmingham_body(),
        leaflet,
    )
    write(
        ROOT / "batesville-winona-indianola" / "index.html",
        "Batesville / Winona / Indianola public scales — CAT on I-55 & US-82 | WeighHere",
        "Three CAT Scales verified on operators’ own pages in north-central Mississippi: Love’s #388 Batesville, Pilot #261 Winona and Love’s #559 Indianola.",
        "bwi",
        "../",
        batesville_winona_indianola_body(),
        leaflet,
    )
    write(
        ROOT / "olive-branch-new-albany-tupelo" / "index.html",
        "Olive Branch / New Albany / Tupelo public scales — CAT on US-78 & I-22 | WeighHere",
        "Four CAT Scales verified on operators’ own pages in north Mississippi: Flying J #677 Olive Branch, Pilot #174 New Albany, Love’s #398 Tupelo and TA Express #0926 Mooreville.",
        "obt",
        "../",
        olive_branch_new_albany_tupelo_body(),
        leaflet,
    )
    write(
        ROOT / "meridian-toomsuba-sandersville" / "index.html",
        "Meridian / Toomsuba / Sandersville public scales — CAT on I-20 & I-59 | WeighHere",
        "Five CAT Scales verified on operators’ own pages in east Mississippi: Love’s #848 Sandersville, Mr. Fuel #1203 and Pilot #388 Meridian, TA #0047 Meridian and Love’s #343 Toomsuba.",
        "mts",
        "../",
        meridian_toomsuba_sandersville_body(),
        leaflet,
    )
    write(
        ROOT / "vicksburg-jackson-canton" / "index.html",
        "Vicksburg / Jackson / Canton public scales — CAT on I-20 & I-55 | WeighHere",
        "Six CAT Scales verified on operators’ own pages in central Mississippi: Love’s #776 Vicksburg, Petro #0506 and Pilot #77 Jackson, Flying J #678 Pearl, Love’s #420 Flowood and Love’s #208 Canton.",
        "vjc",
        "../",
        vicksburg_jackson_canton_body(),
        leaflet,
    )
    write(
        ROOT / "gulfport-biloxi-moss-point" / "index.html",
        "Gulfport / Biloxi / Moss Point public scales — CAT on I-10 & I-59 | WeighHere",
        "Six CAT Scales verified on operators’ own pages in south Mississippi: Love’s #619 Poplarville and Love’s #860 Picayune (I-59), Love’s #595 and Flying J #676 Gulfport (I-10 Exits 28 and 31), Love’s #402 Biloxi (Exit 44), Pilot #586 Moss Point (Exit 69).",
        "gbm",
        "../",
        gulfport_biloxi_moss_point_body(),
        leaflet,
    )
    write(
        ROOT / "baton-rouge-hammond-slidell" / "index.html",
        "Baton Rouge / Hammond / Slidell public scales — CAT on I-10 & I-12 | WeighHere",
        "Ten CAT Scales verified on operators’ own pages in southeast Louisiana: Love’s #240 and Pilot #1439 Port Allen (I-10 Exit 151), ONE9 #79 Denham Springs, Pilot #300 and Petro #0310 Hammond (I-12/I-55), Pilot Kentwood, TA Express Laplace, Love’s #856 Mandeville, TA #0180 Slidell, Pilot Pearl River.",
        "bhs",
        "../",
        baton_rouge_hammond_slidell_body(),
        leaflet,
    )
    write(
        ROOT / "lake-charles-vinton-egan" / "index.html",
        "Lake Charles / Vinton / Egan public scales — CAT on I-10 | WeighHere",
        "Four CAT Scales verified on operators’ own pages on I-10 in southwest Louisiana: Love’s #362 Vinton (Exit 7), Love’s #243 and Pilot #1051 at the Iowa exit east of Lake Charles (Exit 43), Petro #0534 Egan (Exit 76).",
        "lce",
        "../",
        lake_charles_vinton_egan_body(),
        leaflet,
    )
    write(
        ROOT / "boyce-opelousas-lafayette" / "index.html",
        "Boyce / Opelousas / Lafayette public scales — CAT on I-49 and I-10 | WeighHere",
        "Eight CAT Scales verified on operators’ own pages in central Louisiana: Love’s #720 Boyce, Pilot #1105 Bunkie, Love’s #875 Opelousas, Love’s #663 Port Barre, Pilot #274 Breaux Bridge, Love’s #523 Duson, TA #0161 Lafayette, Love’s #897 New Iberia.",
        "bol",
        "../",
        boyce_opelousas_lafayette_body(),
        leaflet,
    )
    write(
        ROOT / "monroe-rayville-tallulah" / "index.html",
        "West Monroe / Monroe / Tallulah public scales — CAT on I-20 | WeighHere",
        "Five CAT Scales verified on operators’ own pages on I-20 in northeast Louisiana: Pilot #428 West Monroe (Exit 112), Love’s #806 Monroe (Exit 124), Pilot #335 Rayville (Exit 138), Love’s #237 and TA #0046 Tallulah (Exit 171).",
        "mrt",
        "../",
        monroe_rayville_tallulah_body(),
        leaflet,
    )
    write(
        ROOT / "shreveport-bossier-minden" / "index.html",
        "Shreveport / Bossier / Minden public scales — CAT on I-20 · I-49 | WeighHere",
        "Eight CAT Scales verified on operators’ own pages around Shreveport, Louisiana: Love’s #209 and Flying J #665 Greenwood (I-20 Exit 3), TA #0237 (Exit 5), Petro #0308 (Exit 8), Love’s #854 (I-49 Exit 215), Pilot #199 Haughton, Love’s #289 Minden and Love’s #858 Mansfield.",
        "sbm",
        "../",
        shreveport_bossier_minden_body(),
        leaflet,
    )
    write(
        ROOT / "tyler-winona" / "index.html",
        "Lindale / Tyler / Winona public scales — CAT on I-20 | WeighHere",
        "Three CAT Scales verified on operators’ own pages along I-20 near Tyler, Texas: Pilot #486 (Exit 562), ONE9 Dealer #1295 (Exit 571A) and Love’s #815 Winona (Exit 575).",
        "tyw",
        "../",
        tyler_winona_body(),
        leaflet,
    )
    write(
        ROOT / "sulphur-springs-texarkana" / "index.html",
        "Caddo Mills / Sulphur Springs / Texarkana public scales — CAT on I-30 | WeighHere",
        "Six CAT Scales verified on operators’ own pages along I-30: Pilot #367 Caddo Mills, Pilot #157 and Love’s #738 Sulphur Springs, Love’s #279 Mount Vernon, Love’s #852 New Boston and Pilot #1284 Nash.",
        "sst",
        "../",
        sulphur_springs_texarkana_body(),
        leaflet,
    )
    write(
        ROOT / "temple-belton-jarrell" / "index.html",
        "Temple / Belton / Jarrell public scales — CAT on I-35 | WeighHere",
        "Three CAT Scales verified on operators’ own pages along I-35: Love’s #719 Troy, TA Express #0449 Belton and Flying J #507 Jarrell.",
        "tbj",
        "../",
        temple_belton_jarrell_body(),
        leaflet,
    )
    write(
        ROOT / "corsicana-buffalo-huntsville" / "index.html",
        "Corsicana / Buffalo / Huntsville public scales — CAT on I-45 | WeighHere",
        "Five CAT Scales verified on operators’ own pages along I-45: Pilot #1283 Corsicana, TA Express #0290 Fairfield, Pilot #1028 Buffalo, Pilot #234 Huntsville and Love’s #468 Willis.",
        "cbh",
        "../",
        corsicana_buffalo_huntsville_body(),
        leaflet,
    )
    write(
        ROOT / "rockwall-terrell-van" / "index.html",
        "Rockwall / Terrell / Van public scales — CAT on I-30 and I-20 | WeighHere",
        "Seven CAT Scales verified on operators’ own pages: TA #0049 and Love’s #283 in Rockwall on I-30, TA #0233 Terrell, Pilot #883 Canton, and Love’s #287, #651 and Pilot #1287 at Van on I-20.",
        "rtv",
        "../",
        rockwall_terrell_van_body(),
        leaflet,
    )
    write(
        ROOT / "south-dallas-ellis-county" / "index.html",
        "South Dallas / Ellis County public scales — CAT on I-20, I-35E, I-45 | WeighHere",
        "Nine CAT Scales verified on operators’ own pages: Love’s #294, Pilot #433 and #726 and TA #0150 on I-20 in Dallas, Love’s #331 Hutchins, Pilot #1290 Red Oak, Love’s #216 Midlothian, #721 Alma and #628 Italy.",
        "sde",
        "../",
        south_dallas_ellis_body(),
        leaflet,
    )
    write(
        ROOT / "hillsboro-waco" / "index.html",
        "Hillsboro / Waco public scales — CAT on I-35 | WeighHere",
        "Six CAT Scales verified on operators’ own pages on I-35: Petro #0533 Carl’s Corner (I-35E Exit 374), TA #0333 (Exit 370) and Love’s #231 Hillsboro (Exit 368A), Pilot #739 and #432 Waco (Exits 331, 328), Love’s #719 Troy (Exit 308).",
        "hwt",
        "../",
        hillsboro_waco_body(),
        leaflet,
    )
    write(
        ROOT / "decatur-rhome-bridgeport" / "index.html",
        "Decatur / Rhome public scales — CAT on US-287 | WeighHere",
        "Four CAT Scales verified on operators’ own pages in Wise County TX: Love’s #380 and Pilot #1140 Rhome, TA Express #0456 Decatur, Love’s #713 Bridgeport. For U-Haul, PPM, RV and horse trailers.",
        "drb",
        "../",
        decatur_rhome_bridgeport_body(),
        leaflet,
    )
    write(
        ROOT / "childress-wichita-falls" / "index.html",
        "Childress / Wichita Falls public scales — CAT on US-287 | WeighHere",
        "Four CAT Scales verified on operators’ own pages on US-287: Pilot #1003 Childress, Love’s #662 Quanah, TA #0945 Vernon, Love’s #269 Wichita Falls. For U-Haul, PPM, RV and horse trailers.",
        "cwf",
        "../",
        childress_wichita_falls_body(),
        leaflet,
    )
    write(
        ROOT / "vega-dumas-dalhart" / "index.html",
        "Vega / Dumas / Dalhart public scales — CAT in the Texas Panhandle | WeighHere",
        "Three CAT Scales verified on operators’ own pages around Amarillo: Pilot #1027 Vega (I-40 Exit 36), Love’s #626 Dumas (US-287), Love’s #836 Dalhart (US-87). For U-Haul, PPM, RV and horse trailers.",
        "vdd",
        "../",
        vega_dumas_dalhart_body(),
        leaflet,
    )
    write(
        ROOT / "amarillo" / "index.html",
        "Amarillo public scales — CAT on I-40 | WeighHere",
        "Six CAT Scales verified on operators’ own pages on I-40 in Amarillo: Love’s #250 (Exit 60), Love’s #200 and TA #0055 (Exit 74), Petro #0307 and Pilot #436 (Exit 75), Flying J #723 (Exit 76). For U-Haul, PPM, RV and horse trailers.",
        "ama",
        "../",
        amarillo_body(),
        leaflet,
    )
    write(
        ROOT / "clovis-hobbs-eunice" / "index.html",
        "Clovis / Hobbs / Eunice public scales — CAT in eastern New Mexico | WeighHere",
        "Three CAT Scales verified on operators’ own pages in eastern New Mexico: Love’s #329 Clovis (US-60), Pilot #557 Hobbs (US-62) and Love’s #760 Eunice (NM-18). For U-Haul, PPM, RV and horse trailers.",
        "che",
        "../",
        clovis_hobbs_eunice_body(),
        leaflet,
    )
    write(
        ROOT / "belen-truth-or-consequences" / "index.html",
        "Belen / Truth or Consequences / I-25 public scales — CAT in central New Mexico | WeighHere",
        "Two CAT Scales verified on Love’s own pages on I-25 between Albuquerque and Las Cruces: Love’s #726 Belen (Exit 191) and Love’s #1045 Truth or Consequences (Exit 79). For U-Haul, PPM, RV and horse trailers.",
        "btc",
        "../",
        belen_truth_or_consequences_body(),
        leaflet,
    )
    write(
        ROOT / "tucumcari-glenrio" / "index.html",
        "Tucumcari / Glenrio / I-40 public scales — CAT in eastern New Mexico | WeighHere",
        "Two CAT Scales verified on operator pages on I-40 in eastern New Mexico: Love’s #262 Tucumcari (Exit 333) and TA Glenrio #0471 (Exit 369) at the Texas line. For U-Haul, PPM, RV and horse trailers.",
        "tg",
        "../",
        tucumcari_glenrio_body(),
        leaflet,
    )
    write(
        ROOT / "moriarty-santa-rosa" / "index.html",
        "Moriarty / Santa Rosa / I-40 public scales — CAT east of Albuquerque | WeighHere",
        "Three CAT Scales verified on operator pages on I-40 east of Albuquerque, NM: Pilot #475 Moriarty (Exit 196), TA Moriarty #0229 (Exit 194) and TA Santa Rosa #0023 (Exit 277). For U-Haul, PPM, RV and horse trailers.",
        "msr",
        "../",
        moriarty_santa_rosa_body(),
        leaflet,
    )
    write(
        ROOT / "medford-central-point" / "index.html",
        "Medford / Central Point / Phoenix / I-5 public scales — CAT in the Rogue Valley | WeighHere",
        "Two CAT Scales verified on operator pages on I-5 around Medford, Oregon: Pilot #391 Central Point (Exit 33) and Petro Phoenix #0324 (Exit 24). For U-Haul, PPM, RV and horse trailers.",
        "mcp",
        "../",
        medford_central_point_i5_body(),
        leaflet,
    )
    write(
        ROOT / "sacramento" / "index.html",
        "Sacramento approaches public scales — Dunnigan, Williams, Lodi, Lathrop CAT | WeighHere",
        "Four I-5 corridor CAT Scales verified on Pilot Flying J and Love’s own pages near Sacramento. No ScaleRegistry dedicated house; CDFA grids not loaded.",
        "sac",
        "../",
        sacramento_body(),
        leaflet,
    )
    write(
        ROOT / "grapevine" / "index.html",
        "Grapevine / I-5 mid-California public scales — Lebec, Santa Nella, Patterson CAT | WeighHere",
        "Four CAT Scales verified on Pilot Flying J and Love’s own pages from the Grapevine to Patterson on I-5. No dedicated house on this stretch; CDFA grids not loaded.",
        "gv",
        "../",
        grapevine_body(),
        leaflet,
    )
    write(
        ROOT / "highway-99" / "index.html",
        "Hwy 99 / Stockton approaches public scales — Ripon, Lodi CAT | WeighHere",
        "Four CAT Scales verified on Pilot Flying J and Love’s own pages: Ripon Flying J #618 and Love’s #223 on CA-99, plus ONE9 #1361 and Love’s #538 Lodi. No dedicated house; CDFA grids not loaded.",
        "h99",
        "../",
        highway99_body(),
        leaflet,
    )
    write(
        ROOT / "madera" / "index.html",
        "Madera / Hwy 99 public scales — Love’s #736, Pilot #365 CAT | WeighHere",
        "Two CAT Scales verified on Love’s and Pilot Flying J own pages at Madera CA-99 Exits 157 and 159. No dedicated house; CDFA Madera grid not loaded.",
        "mad",
        "../",
        madera_body(),
        leaflet,
    )
    write(
        ROOT / "tulare" / "index.html",
        "Tulare / Hwy 99 public scales — Love’s #382, Flying J #1071 CAT | WeighHere",
        "Two CAT Scales verified on Love’s and Pilot Flying J own pages at Tulare CA-99 Exit 85. No dedicated house; CDFA Tulare grid not loaded.",
        "tul",
        "../",
        tulare_body(),
        leaflet,
    )
    write(
        ROOT / "bakersfield" / "index.html",
        "Bakersfield / Hwy 99 public scales — Love's #830, Pilot #613 CAT | WeighHere",
        "Two CAT Scales verified on Love's and Pilot Flying J own pages at Bakersfield Hwy 99 Exits 18 and 39. No dedicated house; CDFA Kern grid not loaded.",
        "bak",
        "../",
        bakersfield_body(),
        leaflet,
    )
    write(
        ROOT / "fresno" / "index.html",
        "Fresno County public scales — Selma dedicated, EZ Trip #1277 Huron CAT | WeighHere",
        "Selma Certified Public Scale plus EZ Trip #1277 Huron CAT verified on Pilot Flying J own page (I-5 Exit 319). Fresno-focused; CDFA Fresno grid not loaded.",
        "fre",
        "../",
        fresno_body(),
        leaflet,
    )
    write(
        ROOT / "merced" / "index.html",
        "Merced / Hwy 99 public scales — Highway 59 Scales, TA Livingston #0170 CAT | WeighHere",
        "Highway 59 Scales (Merced dedicated) plus TA Livingston #0170 CAT verified on TA own page (SR 99 Exit 203). Merced-focused; CDFA Merced grid not loaded.",
        "mer",
        "../",
        merced_body(),
        leaflet,
    )
    write(
        ROOT / "salinas" / "index.html",
        "Salinas / US-101 public scales — Love’s #898, Pilot #237 CAT | WeighHere",
        "Two CAT Scales verified on Love’s and Pilot Flying J own pages at Salinas US-101 Exit 326. No dedicated house; CDFA Monterey grid not loaded.",
        "sal",
        "../",
        salinas_body(),
        leaflet,
    )
    write(
        ROOT / "weed-yreka" / "index.html",
        "Weed / Yreka / I-5 public scales — Pilot #137, EZ Trip #1343 CAT | WeighHere",
        "Two CAT Scales verified on Pilot Flying J own pages at Weed I-5 Exit 745 and Yreka I-5 Exit 776. No dedicated house; CDFA Siskiyou grid not loaded.",
        "wy",
        "../",
        weed_yreka_body(),
        leaflet,
    )
    write(
        ROOT / "corning-orland" / "index.html",
        "Corning / Orland / I-5 public scales — Love’s #410, Pilot #1019 CAT | WeighHere",
        "Two CAT Scales verified on Love’s and Pilot Flying J own pages at Corning I-5 Exit 630 and Orland I-5 Exit 619. No dedicated house; CDFA Tehama/Glenn grids not loaded.",
        "co",
        "../",
        corning_orland_body(),
        leaflet,
    )
    write(
        ROOT / "buttonwillow-lost-hills" / "index.html",
        "Buttonwillow / Lost Hills / I-5 public scales — TA #0160, Love’s #230 CAT | WeighHere",
        "Two CAT Scales verified on TA and Love’s own pages at Buttonwillow I-5 Exit 257 and Lost Hills I-5 Exit 278. No dedicated house; CDFA Kern grid not loaded.",
        "blh",
        "../",
        buttonwillow_lost_hills_body(),
        leaflet,
    )
    write(
        ROOT / "wheeler-ridge" / "index.html",
        "Wheeler Ridge / I-5 public scales — TA #0239, Petro #0327 CAT | WeighHere",
        "Two CAT Scales verified on TA and Petro own pages at Wheeler Ridge I-5 Laval Road / Lake Isabella. Distinct from Flying J Lebec on Grapevine; CDFA Kern grid not loaded.",
        "wr",
        "../",
        wheeler_ridge_body(),
        leaflet,
    )
    write(
        ROOT / "santa-nella" / "index.html",
        "Santa Nella / I-5 public scales — TA #0163, Petro #0346, Love’s #441 CAT | WeighHere",
        "Three CAT Scales verified on TA, Petro, and Love’s own pages at Santa Nella I-5 / Hwy 33. Love’s #441 also on Grapevine; CDFA Merced grid not loaded.",
        "sn",
        "../",
        santa_nella_body(),
        leaflet,
    )
    write(
        ROOT / "central-valley" / "index.html",
        "Central Valley public scales — Selma, Merced, Bakersfield CAT | WeighHere",
        "Selma Certified Public Scale, Highway 59 Scales in Merced, and Kern County CAT Scales at Pilot #613 and Love’s #830 / #230 / #392. CDFA Kern/Fresno/Merced grids not loaded.",
        "cv",
        "../",
        cv_body(),
        leaflet,
    )
    write(
        ROOT / "how-to-weigh-an-rv" / "index.html",
        "How to weigh an RV or fifth-wheel at a CAT Scale | WeighHere",
        "CAT platforms, no corner weights, 2,000 lb minimum, printed California weighmaster ticket. Cited from CAT’s how-to page.",
        "rv",
        "../",
        page_rv(),
    )
    write(
        ROOT / "ppm-dity-southern-california" / "index.html",
        "PPM / DITY weight tickets in Southern California | WeighHere",
        "Empty and full certified tickets, weighmaster signature, California printed certificate vs Weigh My Truck PDF. CAT, CDFA public houses, on-base.",
        "ppm",
        "../",
        page_ppm(),
    )
    write(
        ROOT / "guides" / "ppm-weight-tickets" / "index.html",
        "How to Get PPM Weight Tickets for a U-Haul Move | WeighHere",
        "Empty and full certified weight tickets for a military PPM (DITY) move: what to print, towing, fuel, multiple trips, CAT Scale cost, and California rules.",
        "ppm",
        "../../",
        page_guide_ppm_tickets(),
        guide_ppm_faq_jsonld(),
        gear=False,
    )
    write(
        ROOT / "guides" / "cat-scale-cost" / "index.html",
        "How Much Does a CAT Scale Cost? Prices and How It Works | WeighHere",
        "A CAT Scale weigh is $15.25 and a reweigh $5.25 in the U.S. California weighmaster certificates, reweigh rules, the free app, and how to weigh, from CAT's own pages.",
        "catcost",
        "../../",
        page_guide_cat_cost(),
        guide_cat_faq_jsonld(),
        gear=False,
    )
    write(
        ROOT / "guides" / "uhaul-truck-weight" / "index.html",
        "How Much Does a U-Haul Truck Weigh? Empty Weight & GVWR | WeighHere",
        "Empty weight, max load and GVWR for every U-Haul truck, from U-Haul's own pages, plus why a PPM move still needs certified empty and full weight tickets.",
        "uhaulwt",
        "../../",
        page_guide_uhaul_weight(),
        guide_uhaul_faq_jsonld(),
        gear=False,
    )
    write(
        ROOT / "guides" / "where-to-weigh-a-trailer" / "index.html",
        "Where Can I Get My Trailer Weighed? Trailer Scales Near You | WeighHere",
        "Where to get a trailer weighed near you: CAT Scales and public scale houses, what it costs, how to get the trailer's own weight, and California brake and license limits.",
        "trailerweigh",
        "../../",
        page_guide_trailer_weigh(),
        guide_trailer_faq_jsonld(),
        gear=False,
    )
    write(
        ROOT / "guides" / "car-weight-scales" / "index.html",
        "Car Weight Scales Near Me: How to Weigh Your Car or Pickup | WeighHere",
        "Where to weigh a car or pickup truck: public scale houses and CAT Scales, what a weigh costs, and how to read your door-label GVWR to work out payload for free.",
        "carweight",
        "../../",
        page_guide_car_weight(),
        guide_car_faq_jsonld(),
        gear=False,
    )
    write(
        ROOT / "guides" / "weight-certificate" / "index.html",
        "Where to Get a Certified Weight Certificate Near You | WeighHere",
        "Get a certified weight certificate (weighmaster ticket) at a public scale or CAT Scale. When the California DMV needs one, what it costs, and what must be on it.",
        "weightcert",
        "../../",
        page_guide_weight_certificate(),
        guide_wc_faq_jsonld(),
        gear=False,
    )
    write(
        ROOT / "guides" / "uhaul-weigh-stations" / "index.html",
        "Do U-Haul Trucks Have to Stop at Weigh Stations? | WeighHere",
        "U-Haul says household moves usually don't have to stop, but rules vary by state. In California rental trucks must stop when open. What U-Haul and Caltrans say.",
        "uhaulws",
        "../../",
        page_guide_uhaul_weigh_stations(),
        guide_ws_faq_jsonld(),
        gear=False,
    )
    write(
        ROOT / "guides" / "tongue-weight" / "index.html",
        "How to Weigh a Travel Trailer and Check Tongue Weight | WeighHere",
        "Weigh a loaded travel trailer at a CAT Scale and work out tongue weight with two passes. GVWR, GCWR, GAWR and the 10-15% tongue rule, from official sources.",
        "tongue",
        "../../",
        page_guide_tongue(),
        guide_tongue_faq_jsonld(),
        gear=False,
    )
    write(
        ROOT / "horse-trailer" / "index.html",
        "Weigh a horse trailer: CAT vs mill vs landfill | WeighHere",
        "Do not unload horses at a Pilot. Call-ahead script. CAT vs dedicated public house vs grain mill. Livestock unknown unless sourced.",
        "horse",
        "../",
        page_horse(),
    )
    write(
        ROOT / "dump-trailer" / "index.html",
        "Dump trailer & landfill scales — call-first gates vs ticket shops | WeighHere",
        "When to use a dedicated public scale, CAT, or a landfill gate for a dump trailer. Riverside County and Miramar gate hours; walk-up tickets not verified.",
        "dump",
        "../",
        page_dump(),
    )
    write(
        ROOT / "cat-2000-lb-minimum" / "index.html",
        "CAT Scale 2,000 lb minimum — cars and light trailers | WeighHere",
        "CAT will not weigh under 2,000 lb. Where to take a car, empty utility trailer, motorcycle trailer, or small boat trailer in Los Angeles County.",
        "catmin",
        "../",
        page_catmin(),
    )
    write(
        ROOT / "public-scale-vs-weigh-station" / "index.html",
        "Public scale vs highway weigh station | WeighHere",
        "CAT and dedicated houses sell tickets. CHP weigh stations are enforcement. U-Haul GVWR mix-up described from Caltrans, not as legal advice.",
        "vs",
        "../",
        page_vs(),
    )
    write(
        ROOT / "about.html",
        "About WeighHere — sources, CDFA disclaimer, affiliate disclosure",
        "Independent public-scale directory. How listings are compiled, CDFA accuracy disclaimer, call-ahead policy, Amazon Associates disclosure.",
        "about",
        "",
        page_about(),
    )
    write(
        ROOT / "ppm-weigh-checklist" / "index.html",
        "Free PPM weigh-day checklist (printable) | WeighHere",
        "One-page printable checklist for empty and full weight tickets on a military PPM / DITY or U-Haul move, from DFAS, Military OneSource, Army, Navy and CAT Scale guidance.",
        "ppm", "../", page_checklist(),
    )
    write(
        ROOT / "thanks" / "index.html",
        "Thanks for signing up | WeighHere",
        "Your free PPM weigh-day checklist.",
        "about", "../", page_thanks(), extra_head='<meta name="robots" content="noindex">',
    )
    write(
        ROOT / "privacy.html",
        "Privacy Policy — WeighHere",
        "Privacy policy for WeighHere public scale directory. No accounts, analytics if any, Cloudflare/Netlify hosting, contact for data questions.",
        "privacy",
        "",
        page_privacy(),
    )
    write(
        ROOT / "contact.html",
        "Contact — WeighHere",
        "Contact WeighHere for corrections, affiliate inquiries, or data questions. Email support@weighhere.com (Andy Halvorsen).",
        "contact",
        "",
        page_contact(),
    )
    write(
        ROOT / "disclosure.html",
        "Affiliate Disclosure — WeighHere",
        "Affiliate disclosure for WeighHere. As an Amazon Associate, WeighHere earns from qualifying purchases. Amazon Associates is the only live program; others are under consideration.",
        "disclosure",
        "",
        page_disclosure(),
    )

    (ROOT / "404.html").write_text(
        header("about", "", "Not found | WeighHere", "Page not found.")
        + """<main id="main"><section class="page-head"><div class="wrap">
        <h1>No page at this address</h1>
        <p class="lede">Start with <a href="/">Los Angeles County public scales</a>, <a href="/san-diego/">San Diego County</a>, <a href="/phoenix/">Phoenix metro</a>, <a href="/casa-grande-eloy/">Casa Grande / Eloy / I-10</a>, <a href="/gila-bend-yuma/">Gila Bend / Yuma / I-8</a>, <a href="/quartzsite-ehrenberg/">Quartzsite / Ehrenberg / I-10</a>, <a href="/kingman/">Kingman / I-40</a>, <a href="/tucson-benson/">Tucson / Benson / I-10</a>, <a href="/flagstaff-winslow/">Flagstaff / Winslow / I-40</a>, <a href="/gallup-milan/">Gallup / Jamestown / Milan / I-40 (NM)</a>, <a href="/albuquerque/">Albuquerque / I-40 · I-25 (NM)</a>, <a href="/moriarty-santa-rosa/">Moriarty / Santa Rosa / I-40 (NM)</a>, <a href="/tucumcari-glenrio/">Tucumcari / Glenrio / I-40 (NM)</a>, <a href="/belen-truth-or-consequences/">Belen / Truth or Consequences / I-25 (NM)</a>, <a href="/clovis-hobbs-eunice/">Clovis / Hobbs / Eunice (eastern NM)</a>, <a href="/las-cruces-deming-lordsburg/">Las Cruces / Deming / Lordsburg / I-10 (NM)</a>, <a href="/el-paso-santa-teresa/">El Paso / Anthony / Santa Teresa / I-10 (TX · NM)</a>, <a href="/amarillo/">Amarillo / I-40 (TX)</a>, <a href="/van-horn-fort-stockton-pecos/">Van Horn / Fort Stockton / Pecos (TX)</a>, <a href="/odessa-midland-big-spring/">Monahans / Odessa / Midland / Big Spring (TX)</a>, <a href="/sweetwater-abilene-cisco/">Sweetwater / Abilene / Cisco (TX)</a>, <a href="/weatherford-fort-worth/">Weatherford / Fort Worth west (TX)</a>, <a href="/vega-dumas-dalhart/">Vega / Dumas / Dalhart (TX Panhandle)</a>, <a href="/childress-wichita-falls/">Childress / Quanah / Vernon / Wichita Falls (TX)</a>, <a href="/decatur-rhome-bridgeport/">Decatur / Rhome / Bridgeport (TX)</a>, <a href="/fort-worth-denton/">Fort Worth / Denton / I-35W (TX)</a>, <a href="/mayer/">Mayer / Cordes Lakes / I-17</a>, <a href="/white-hills/">White Hills / Henderson / US-93</a>, <a href="/lake-havasu/">Lake Havasu / I-40 Exit 9</a>, <a href="/las-vegas/">Las Vegas / I-15</a>, <a href="/reno-sparks/">Reno / Sparks / Fernley / I-80</a>, <a href="/elko-winnemucca/">Winnemucca / Elko / Wells / I-80</a>, <a href="/st-george-cedar-city/">St. George / Cedar City / I-15</a>, <a href="/fillmore-nephi/">Fillmore / Nephi / I-15</a>, <a href="/springville-salt-lake/">Springville / Salt Lake / I-15</a>, <a href="/brigham-ogden/">Brigham / Ogden / I-15</a>, <a href="/mccammon-idaho-falls/">McCammon / Idaho Falls / I-15</a>, <a href="/boise-treasure-valley/">Boise / Treasure Valley / I-84</a>, <a href="/twin-falls-burley/">Twin Falls / Burley / I-84</a>, <a href="/spokane-post-falls/">Spokane / Post Falls / I-90</a>, <a href="/north-bend-ellensburg/">North Bend / Ellensburg / I-90</a>, <a href="/moses-lake-ritzville/">Moses Lake / Ritzville / I-90</a>, <a href="/pasco-prosser/">Pasco / Prosser / Tri-Cities</a>, <a href="/portland-troutdale/">Portland / Troutdale / Aurora</a>, <a href="/eugene-albany-roseburg/">Albany / Eugene / Roseburg / I-5</a>, <a href="/ontario-baker-city/">Ontario / Baker City / I-84</a>, <a href="/madras-klamath-falls/">Madras / Klamath Falls / US-97</a>, <a href="/biggs-boardman-stanfield/">Biggs / Boardman / Stanfield / I-84</a>, <a href="/medford-central-point/">Medford / Central Point / Phoenix / I-5</a>, <a href="/sacramento/">Sacramento approaches</a>, <a href="/grapevine/">Grapevine / I-5 mid-CA</a>, <a href="/highway-99/">Hwy 99 / Stockton</a>, <a href="/madera/">Madera / Hwy 99</a>, <a href="/tulare/">Tulare / Hwy 99</a>, <a href="/bakersfield/">Bakersfield / Hwy 99</a>, <a href="/fresno/">Fresno / Hwy 99 · I-5</a>, <a href="/merced/">Merced / Hwy 99</a>, <a href="/salinas/">Salinas / US-101</a>, <a href="/weed-yreka/">Weed / Yreka / I-5</a>, <a href="/corning-orland/">Corning / Orland / I-5</a>, <a href="/buttonwillow-lost-hills/">Buttonwillow / Lost Hills / I-5</a>, <a href="/wheeler-ridge/">Wheeler Ridge / I-5</a>, <a href="/santa-nella/">Santa Nella / I-5</a>, <a href="/central-valley/">Central Valley</a>, <a href="/dump-trailer/">Dump trailer</a>, <a href="/inland-empire/">Inland Empire</a>, <a href="/i-15/">I-15 / High Desert</a>, <a href="/coachella/">Coachella Valley / I-10</a>, <a href="/ontario/">Ontario / I-10 West</a>, <a href="/imperial/">Imperial / Hwy 86</a>, <a href="/antelope-valley/">Antelope Valley</a>, <a href="/mojave/">Mojave / Hwy 58</a>, or <a href="/about.html">About</a>.</p>
        </div></section></main>"""
        + footer(""),
        encoding="utf-8",
    )
    print("wrote 404.html")
    import subprocess, sys as _sys
    for tool in ("tools/add_canonicals.py", "tools/seo.py"):
        subprocess.run([_sys.executable, str(ROOT / tool)], check=True)


if __name__ == "__main__":
    main()
