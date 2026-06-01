import streamlit as st
import colorsys
import re

st.set_page_config(
    page_title="カラーパレットツール",
    page_icon="🎨",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    .block-container { padding-top: 1.2rem; padding-bottom: 1.2rem; }
    .stTextInput label { font-size: 0.85rem; }
    .color-swatch { display: inline-block; border-radius: 6px; border: 1px solid #555; margin: 3px; }
    .group-label { font-size: 0.95rem; color: #aaa; margin-bottom: 6px; font-weight: 500; letter-spacing: 0.3px; }
    .input-row { margin-bottom: 0.6rem; }
    hr { margin: 0.6rem 0; opacity: 0.4; }
    .tip-text { font-size: 1.05rem; color: #000000; margin-bottom: 0.6rem; line-height: 1.5; }
    .stAlert > div { font-size: 0.95rem; }
    .color-code-text { font-size: 0.8rem; font-family: monospace; }
    /* Compact layout: reduce spacing around buttons */
    .compact-row { margin-bottom: 0.2rem; }
    .compact-column .stButton { margin-bottom: 0; padding: 0; }
    .compact-column div[data-testid="column"] { padding: 0 2px; }
    .adjust-label { font-weight: 600; font-size: 0.95rem; line-height: 2.5; margin-right: 4px; }
</style>
""", unsafe_allow_html=True)

def hex_to_rgb(hex_code):
    hex_code = hex_code.lstrip('#')
    if len(hex_code) != 6:
        return None
    try:
        r = int(hex_code[0:2], 16)
        g = int(hex_code[2:4], 16)
        b = int(hex_code[4:6], 16)
        return (r, g, b)
    except ValueError:
        return None

def rgb_to_hex(r, g, b):
    return f"#{r:02x}{g:02x}{b:02x}"

def rgb_to_hsv(r, g, b):
    return colorsys.rgb_to_hsv(r/255.0, g/255.0, b/255.0)

def hsv_to_rgb(h, s, v):
    r, g, b = colorsys.hsv_to_rgb(h, s, v)
    return (int(r*255), int(g*255), int(b*255))

def rotate_hue(h, degrees):
    return (h + degrees/360.0) % 1.0

def generate_color_group(hex_code, offsets, label):
    rgb = hex_to_rgb(hex_code)
    if rgb is None:
        return []
    h, s, v = rgb_to_hsv(*rgb)
    colors = []
    for offset in offsets:
        new_h = rotate_hue(h, offset)
        new_rgb = hsv_to_rgb(new_h, s, v)
        new_hex = rgb_to_hex(*new_rgb)
        colors.append(new_hex)
    return colors

def generate_color_group_from_hsv(h, s, v, offsets):
    """Generate color hexes from HSV, applying hue offsets."""
    colors = []
    for offset in offsets:
        new_h = rotate_hue(h, offset)
        new_rgb = hsv_to_rgb(new_h, s, v)
        new_hex = rgb_to_hex(*new_rgb)
        colors.append(new_hex)
    return colors

def snap_to_options(value, options):
    """Snap value to the nearest option."""
    return min(options, key=lambda x: abs(x - value))

def display_palette(hex_input, key_prefix):
    """Display color palette for a single hex input. key_prefix is used to ensure unique markdown/anchor."""
    if not re.fullmatch(r'#[0-9a-fA-F]{6}', hex_input):
        return
    st.markdown(f'<div class="group-label">入力色 {key_prefix}</div>', unsafe_allow_html=True)
    cols = st.columns([1, 4])
    with cols[0]:
        swatch = f'<div class="color-swatch" style="background-color:{hex_input}; width:100px; height:100px;"></div>'
        st.markdown(f'{swatch} <span class="color-code-text" style="font-size:0.9rem;">{hex_input}</span>', unsafe_allow_html=True)
    st.markdown("<hr style='margin:0.8rem 0;'>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    analogous = generate_color_group(hex_input, [30, -30], "類似色")
    with col1:
        st.markdown('<div class="group-label">類似色 (±30°)</div>', unsafe_allow_html=True)
        a_cols = st.columns(2)
        for i, ac in enumerate(a_cols):
            with ac:
                swatch = f'<div class="color-swatch" style="background-color:{analogous[i]}; width:65px; height:65px;"></div>'
                st.markdown(f'{swatch}<br><span class="color-code-text" style="font-size:0.85rem;">{analogous[i]}</span>', unsafe_allow_html=True)
    opposite = generate_color_group(hex_input, [180], "反対色")
    with col2:
        st.markdown('<div class="group-label">反対色 (補色 180°)</div>', unsafe_allow_html=True)
        swatch = f'<div class="color-swatch" style="background-color:{opposite[0]}; width:75px; height:75px;"></div>'
        st.markdown(f'{swatch}<br><span class="color-code-text" style="font-size:0.85rem;">{opposite[0]}</span>', unsafe_allow_html=True)
    split = generate_color_group(hex_input, [150, 210], "補色(スプリット)")
    with col3:
        st.markdown('<div class="group-label">補色 (スプリットコンプリメンタリ ±150°±210°)</div>', unsafe_allow_html=True)
        s_cols = st.columns(2)
        for i, sc in enumerate(s_cols):
            with sc:
                swatch = f'<div class="color-swatch" style="background-color:{split[i]}; width:65px; height:65px;"></div>'
                st.markdown(f'{swatch}<br><span class="color-code-text" style="font-size:0.85rem;">{split[i]}</span>', unsafe_allow_html=True)

st.divider()
# 使い方アドバイス
st.markdown("<div class='tip-text'>💡 <b>使い方:</b> 類似色(±30°)で統一感、反対色(180°)で強調、スプリットコンプリメンタリ(±150°±210°)でバランスの良い配色に</div>", unsafe_allow_html=True)

# UI
st.markdown("### 🎨 カラーパレット (5色入力)")

input_defaults = ["#156082", "#E97132", "#196B24", "#0F9ED5", "#A02B93"]

for i in range(5):
    cols = st.columns([2.5, 1.2, 2.5, 1.2, 2.5])
    with cols[0]:
        hex_input = st.text_input(
            f"色 {i+1}",
            value=input_defaults[i],
            max_chars=7,
            placeholder="#RRGGBB",
            key=f"hex_input_{i}"
        )
    if hex_input and len(hex_input) > 0:
        if re.fullmatch(r'#[0-9a-fA-F]{6}', hex_input):
            rgb = hex_to_rgb(hex_input)
            h, s, v = rgb_to_hsv(*rgb)
            # Adjustments: Saturation and Value only (no hue offset) - always visible
            # 調整ラベルとボタンを1行に横並び
            adj_row = st.columns([1., 1., 1., 1., 1., 1.])
            with adj_row[0]:
                st.markdown('<div class="adjust-label">調整</div>', unsafe_allow_html=True)
            # ボタン：リセット, 彩度（-20%, -40%）, 明度（-20%, -40%）
            with adj_row[1]:
                if st.button("リセット", key=f"reset_btn_{i}"):
                    st.session_state[f"sat_factor_{i}"] = 1.0
                    st.session_state[f"val_factor_{i}"] = 1.0
            with adj_row[2]:
                if st.button("彩度-20%", key=f"val20_btn_{i}"):
                    st.session_state[f"val_factor_{i}"] = 0.8
            with adj_row[3]:
                if st.button("彩度-40%", key=f"val40_btn_{i}"):
                    st.session_state[f"val_factor_{i}"] = 0.6
            with adj_row[4]:
                if st.button("明度-20%", key=f"sat20_btn_{i}"):
                    st.session_state[f"sat_factor_{i}"] = 0.8
            with adj_row[5]:
                if st.button("明度-40%", key=f"sat40_btn_{i}"):
                    st.session_state[f"sat_factor_{i}"] = 0.6
            sat_factor = st.session_state.get(f"sat_factor_{i}", 1.0)
            val_factor = st.session_state.get(f"val_factor_{i}", 1.0)
            # Apply adjustments (no hue offset)
            adj_h = h
            adj_s = min(1.0, max(0.0, s * sat_factor))
            adj_v = min(1.0, max(0.0, v * val_factor))
            adj_hex = rgb_to_hex(*hsv_to_rgb(adj_h, adj_s, adj_v))
            # Display using adjusted color
            with cols[1]:
                st.markdown('<div class="group-label" style="font-size:0.85rem;">調整色</div>', unsafe_allow_html=True)
                swatch = f'<div class="color-swatch" style="background-color:{adj_hex}; width:42px; height:42px;"></div>'
                st.markdown(f'{swatch}<br><span class="color-code-text" style="font-size:0.8rem;">{adj_hex}</span>', unsafe_allow_html=True)
            analogous = generate_color_group_from_hsv(adj_h, adj_s, adj_v, [30, -30])
            with cols[2]:
                st.markdown('<div class="group-label" style="font-size:0.85rem;">類似色</div>', unsafe_allow_html=True)
                a_cols = st.columns(2)
                for idx, ac in enumerate(a_cols):
                    with ac:
                        swatch = f'<div class="color-swatch" style="background-color:{analogous[idx]}; width:36px; height:36px;"></div>'
                        st.markdown(f'{swatch}<br><span class="color-code-text" style="font-size:0.8rem;">{analogous[idx]}</span>', unsafe_allow_html=True)
            opposite = generate_color_group_from_hsv(adj_h, adj_s, adj_v, [180])
            with cols[3]:
                st.markdown('<div class="group-label" style="font-size:0.85rem;">反対色</div>', unsafe_allow_html=True)
                swatch = f'<div class="color-swatch" style="background-color:{opposite[0]}; width:36px; height:36px;"></div>'
                st.markdown(f'{swatch}<br><span class="color-code-text" style="font-size:0.8rem;">{opposite[0]}</span>', unsafe_allow_html=True)
            split = generate_color_group_from_hsv(adj_h, adj_s, adj_v, [150, 210])
            with cols[4]:
                st.markdown('<div class="group-label" style="font-size:0.85rem;">補色</div>', unsafe_allow_html=True)
                s_cols = st.columns(2)
                for idx, sc in enumerate(s_cols):
                    with sc:
                        swatch = f'<div class="color-swatch" style="background-color:{split[idx]}; width:36px; height:36px;"></div>'
                        st.markdown(f'{swatch}<br><span class="color-code-text" style="font-size:0.8rem;">{split[idx]}</span>', unsafe_allow_html=True)
        else:
            st.error(f"色 {i+1}: 有効な#RRGGBB形式で入力してください")
    else:
        st.info(f"色 {i+1}: カラーコードを入力するとパレットが表示されます")