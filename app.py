from datetime import datetime
import json
import os
import urllib.request

MIN_FOLLOWERS = 500
HISTORY_FILE = "history.json"
OUTPUT_FILE = "ranking.json"

DEFAULT_TEAMS = [
    {"name": "Crazy Raccoon", "handle": "crazyraccoon406"},
    {"name": "ZETA DIVISION", "handle": "zetadivision"},
    {"name": "REJECT", "handle": "RC_REJECT"},
    {"name": "Riddle", "handle": "RIDDLEORDER"},
    {"name": "DetonatioN FocusMe", "handle": "team_detonation"},
    {"name": "QT DIG∞", "handle": "QT_DIG"},
    {"name": "LYNX e-sports", "handle": "LYNX_e_sports"},
    {"name": "CREST GAMING", "handle": "crest_gaming"},
    {"name": "DELTA ESPORTS", "handle": "DELTAGG058"},
    {"name": "ENTER FORCE.36", "handle": "ENTERFORCE_36"},
    {"name": "VAMOS", "handle": "VAMOS_FN"},
    {"name": "AMORIS", "handle": "Clan_AMORIS"},
    {"name": "Liberta Building", "handle": "Libertabuilding"},
    {"name": "gents", "handle": "gents_2022"},
    {"name": "A2", "handle": "A2__jp"},
    {"name": "NEXUS", "handle": "NEXUS_FNClan"},
    {"name": "AXIS e-Sports", "handle": "Axs_JP"},
    {"name": "ECS e-Sports", "handle": "ECS_esports"},
    {"name": "IGNUM", "handle": "IGM_Esports"},
    {"name": "YOTTA", "handle": "Yottatm"},
    {"name": "HELIX e-Sports", "handle": "HELIX_es"},
    {"name": "TEQWING e-Sports", "handle": "TEQWING"},
    {"name": "EDGE", "handle": "EDGE_CPT"},
    {"name": "GENIUS e-sports", "handle": "GENIUS_teamjp"},
    {"name": "BLUE BEES.ESP", "handle": "bluebeosesp"},
    {"name": "SETOUCHI SPARKS", "handle": "SETOUCHI_SPARKS"},
    {"name": "FISTERIA", "handle": "FISTERIA_itn"},
    {"name": "宙AIM", "handle": "sora_AIM_JP"},
    {"name": "KIT StarLeven KYUSHU", "handle": "starleven_kit"},
    {"name": "FUNNY", "handle": "FUNNYGAMEJP"},
    {"name": "STRIDERZ | ストライダーズ", "handle": "striderznagano"},
    {"name": "Frenzy", "handle": "FRENZY_FZ"},
    {"name": "RAID Ops", "handle": "TMRAID71"},
    {"name": "O2esports", "handle": "O2e_official"},
    {"name": "[ in via ] e sports team", "handle": "Invia_FN"},
    {"name": "NEOS", "handle": "NEOSCLAN_FN"},
    {"name": "orz e-Sports", "handle": "ownerz_fn"},
    {"name": "Absolute First", "handle": "A1st_FN"},
    {"name": "Counter Attackers", "handle": "CAC_1st"},
    {"name": "Faction Origin", "handle": "FactionOrigin"},
    {"name": "Acris 【ALEST E-sports】", "handle": "Acris_FN"},
    {"name": "Nova:) E-sports", "handle": "_Novajp"},
    {"name": "NŁT", "handle": "nlt_1st_"},
    {"name": "SEIZE", "handle": "SEIZE_SE"},
    {"name": "BARON Clan", "handle": "_BARON_Clan"},
    {"name": "Esports Team KC", "handle": "KCclan_FN"},
    {"name": "EGK E-Sports", "handle": "EGK_FNteam"},
    {"name": "BoF e-sports", "handle": "BetBof"},
    {"name": "xRB", "handle": "1Orb_"},
    {"name": "Alpha", "handle": "Alpha_fn28"},
    {"name": "★A_α", "handle": "A_a_TM4"},
    {"name": "FANCY", "handle": "FANCY374"},
    {"name": "Celis", "handle": "Celis_1st"},
    {"name": "BARON UNDERGROUND", "handle": "BaronUnderworld"},
    {"name": "Aile9", "handle": "Aile9_Esports"},
    {"name": "OBI E-sports", "handle": "OBI_win1"},
    {"name": "ACT.JAPAN", "handle": "ACT_JAPAN2024"},
    {"name": "ReLit", "handle": "ReLit_e_sports"},
    {"name": "POTATO e-sports 【ptt】", "handle": "nlt_ptt"},
    {"name": "IcePlanetFuture", "handle": "IPF_e_sports"},
    {"name": "Hb", "handle": "herb_e_sports"},
    {"name": "Beryl", "handle": "Beryl_Esports"},
    {"name": "ATRCT", "handle": "ATRCT_JP"},
    {"name": "SVR | Savior Esports", "handle": "SaviorESP"},
    {"name": "ECG e-Sports team", "handle": "ECSsecond"},
    {"name": "【FPG】Fair Play Games", "handle": "fpgesports2022"},
    {"name": "\" SKY-HIGH \"", "handle": "TEAM_SKY_HIGH"},
    {"name": "VECTOR", "handle": "Vectorfn_"},
    {"name": "Team ARES", "handle": "ARES_FN_TM"},
    {"name": "NextStaRs", "handle": "NXSR_CUP"},
    {"name": "LTW(Learn To Win)", "handle": "LTWe_sports"},
    {"name": "Team ONXY", "handle": "Team_ONYXWIN"},
    {"name": "HST", "handle": "HSTCLAN_FN"},
    {"name": "ZYNBL 2nd", "handle": "ZYNBL_2nd"},
    {"name": "NexF Esports", "handle": "nexf_esp"},
    {"name": "Blue Phoenix", "handle": "Blue_Phoenix_fn"},
    {"name": "Exviol 【EXV】", "handle": "TeamExviol"},
    {"name": "Life", "handle": "Life_esports_jp"},
    {"name": "CALM e-sports", "handle": "CALMe_sports"},
    {"name": "Fly to The World", "handle": "FlytoTheWorldFN"},
    {"name": "SaKuReign e-sports", "handle": "SaKuReign_est"},
    {"name": "MOET", "handle": "Moet_fortnite"},
    {"name": "trigger", "handle": "trigger__org"},
    {"name": "Iłł Vision 💦", "handle": "Vision_ILL_ESP"},
    {"name": "G'z", "handle": "Gz_e_Sports"},
    {"name": "NO SLEEP", "handle": "NOSLEEP_ft"},
    {"name": "Xenesis e-sports", "handle": "Xenesis_esports"},
    {"name": "ZENITH", "handle": "ZEN_e_sports"},
    {"name": "Cue.", "handle": "cue_est"},
]


def fetch_x_followers(handle):
    url = f"https://cdn.syndication.twimg.com/widgets/followbutton/info.json?screen_names={handle}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read().decode())
            if isinstance(data, list) and len(data) > 0:
                return data[0].get("followers_count", 0)
    except Exception as e:
        print(f"[{handle}] 取得失敗: {e}")
    return None


def main():
    history = {}
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            history = json.load(f)

    ranking_list = []
    for team in DEFAULT_TEAMS:
        handle = team["handle"]
        name = team["name"]
        followers = fetch_x_followers(handle)

        if followers is None or followers < MIN_FOLLOWERS:
            continue

        prev_followers = history.get(handle, {}).get("followers", followers)
        diff = followers - prev_followers

        ranking_list.append(
            {
                "name": name,
                "handle": f"@{handle}",
                "url": f"https://x.com/{handle}",
                "followers": followers,
                "diff": diff,
            }
        )

    ranking_list.sort(key=lambda x: (x["followers"], x["diff"]), reverse=True)

    for rank, item in enumerate(ranking_list, start=1):
        item["rank"] = rank

    new_history = {
        item["handle"].replace("@", ""): {
            "followers": item["followers"],
            "updated_at": datetime.now().isoformat(),
        }
        for item in ranking_list
    }
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(new_history, f, ensure_ascii=False, indent=2)

    output_data = {
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "teams": ranking_list,
    }
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
