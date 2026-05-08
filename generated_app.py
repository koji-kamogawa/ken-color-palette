import streamlit as st
import colorsys

def rgb_to_hsl(r, g, b):
    r_norm = r / 255.0
    g_norm = g / 255.0
    b_norm = b / 255.0
    h, l, s = colorsys.rgb_to_hls(r_norm, g_norm, b_norm)
    return h, s, l

def hsl_to_rgb(h, s, l):
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return round(r * 255), round(g * 255), round(b * 255)

def complementary_color(r, g, b):
    h, s, l = rgb_to_hsl(r, g, b)
    h_new = (h + 0.5) % 1.0
    return hsl_to_rgb(h_new, s, l)

def format_color_info(r, g, b, label):
    hex_color = f"#{r:02x}{g:02x}{b:02x}"
    box_html = f"""
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 4px;">
        <div style="background-color: {hex_color}; width: 36px; height: 36px; border-radius: 6px; border: 1px solid #ccc; flex-shrink: 0;"></div>
        <div style="font-size: 0.8rem;">
            <strong>{label}</strong><br>
            RGB: {r}, {g}, {b}<br>
            HEX: {hex_color}
        </div>
    </div>
    """
    return box_html

# Trivia for each color by category and index
COLOR_TRIVIA = {
    "ノーマル": [
        "ビジネスシーンで信頼感を与える落ち着いた赤。アクセントに使うと効果的。",
        "親しみやすさと活力を表現。タイトルや強調に適している。",
        "注意を引く黄色。明るすぎないので背景色としても使いやすい。",
        "安定と成長を象徴。グラフの増加傾向を表すのに最適。",
        "クールな印象の青。企業の信頼性を高める配色に。",
        "知的でプロフェッショナルな雰囲気。見出しや枠線に。",
        "高級感と創造性を演出。ポイントカラーとして使うと洗練される。",
        "女性的な印象を与える赤紫。柔らかいアクセントに。",
        "冷静でバランスの取れた色。データの比較表示に。",
        "ニュートラルでどんな色とも調和。文字色や背景に万能。",
        "温かみのある茶色。自然や伝統を感じさせる。",
        "落ち着いた緑。安全や環境を連想させる。"
    ],
    "ビビッド": [
        "最も強い赤。緊急性や情熱を伝えたいときに。多用注意。",
        "元気で陽気なオレンジ。クリエイティブな場面に。",
        "最も明るい黄色。視線を集めたい場所に最適。",
        "鮮やかな緑で生命力を表現。環境関連の資料に。",
        "クリアなシアン。爽快感や清潔感を演出。",
        "強い青でプロフェッショナル。ただし暗い背景では注意。",
        "インパクトのあるマゼンタ。ポップな印象に。",
        "鮮やかなピンク。女性向け商品やイベントに。",
        "明るい黄緑。フレッシュなイメージを与える。",
        "鮮やかな青。テクノロジーや未来を連想。",
        "強烈な紫。特別感や高級感を強調したいときに。",
        "柔らかいピンク。可愛らしさや優しさを表現。"
    ],
    "ハーフトーン": [
        "優しいピンク。赤ちゃんや恋愛テーマにぴったり。",
        "暖かみのあるピーチ。親しみやすい印象に。",
        "淡いレモンイエロー。明るく楽しい雰囲気に。",
        "柔らかな緑。自然でリラックスした印象。",
        "爽やかなライトブルー。清涼感や透明感を演出。",
        "ラベンダー色。優雅でロマンチックなシーンに。",
        "淡いマゼンタ。甘すぎないアクセントとして。",
        "ベージュ系の肌色。温かみのある背景色に。",
        "ペールティール。北欧テイストなどにも合う。",
        "淡いゴールド。高級感を抑えめに演出。",
        "落ち着いたモーブ。大人っぽい中間色。",
        "グレイッシュな青紫。シックでモダンな印象。"
    ]
}

def display_colors(colors, category_name):
    cols = st.columns(4)
    trivia_list = COLOR_TRIVIA.get(category_name, [""]*12)
    for idx, (r, g, b) in enumerate(colors):
        with cols[idx % 4]:
            cr, cg, cb = complementary_color(r, g, b)
            original_html = format_color_info(r, g, b, "元の色")
            complement_html = format_color_info(cr, cg, cb, "補色")
            trivia = trivia_list[idx] if idx < len(trivia_list) else ""
            trivia_html = f"""
            <div style="font-size: 0.75rem; color: #555; margin-top: 4px; border-left: 3px solid #aaa; padding-left: 6px;">
                💡 {trivia}
            </div>
            """
            st.html(original_html + complement_html + trivia_html)

def main():
    st.set_page_config(page_title="パワーポイント向けカラーコーディネーター", layout="wide")
    st.title("🎨 パワーポイント色使いデザイン カラーコーディネーター")
    st.markdown("3種類のカラーパレット（各12色）とその補色を表示します。各色のうんちくもご覧ください。")

    tab1, tab2, tab3 = st.tabs(["ノーマル", "ビビッド", "ハーフトーン"])

    with tab1:
        st.header("ノーマル（落ち着いたベーシックカラー）")
        st.caption("ビジネス資料やフォーマルな場面に適した12色")
        display_colors(NORMAL_COLORS, "ノーマル")

    with tab2:
        st.header("ビビッド（鮮やかなハイコントラスト）")
        st.caption("プレゼンテーションで注目を集めたい時に適した12色")
        display_colors(VIVID_COLORS, "ビビッド")

    with tab3:
        st.header("ハーフトーン（パステル・中間色）")
        st.caption("優しい印象や洗練されたデザインに適した12色")
        display_colors(HALFTONE_COLORS, "ハーフトーン")

    st.markdown("---")
    st.info("各色のRGB値と16進数値を参考に、PowerPointのカスタムカラーとして設定してください。補色は色相環で正反対の色です。")

NORMAL_COLORS = [
    (192, 0, 0), (255, 102, 0), (255, 204, 0), (0, 128, 0),
    (0, 102, 204), (51, 51, 153), (102, 0, 153), (153, 51, 102),
    (0, 153, 153), (102, 102, 102), (153, 102, 51), (51, 102, 51)
]

VIVID_COLORS = [
    (255, 0, 0), (255, 128, 0), (255, 255, 0), (0, 255, 0),
    (0, 255, 255), (0, 0, 255), (255, 0, 255), (255, 0, 128),
    (128, 255, 0), (0, 128, 255), (128, 0, 255), (255, 128, 128)
]

HALFTONE_COLORS = [
    (255, 182, 193), (255, 218, 185), (255, 255, 153), (173, 255, 173),
    (173, 216, 230), (221, 160, 221), (255, 182, 255), (255, 228, 196),
    (176, 224, 230), (240, 230, 140), (188, 143, 143), (169, 169, 169)
]

if __name__ == "__main__":
    main()