import streamlit as st

# ここを書き換えるだけです！
st.title("オセロゲーム🟥🟦")

# --- 1. ゲームの初期設定 ---
if "board" not in st.session_state:
    # 8x8の盤面（0:なし, 1:黒, -1:白）
    st.session_state.board = [[0]*8 for _ in range(8)]
    # 初期配置
    st.session_state.board[3][3] = -1
    st.session_state.board[4][4] = -1
    st.session_state.board[3][4] = 1
    st.session_state.board[4][3] = 1

if "turn" not in st.session_state:
    st.session_state.turn = 1  # 1:黒の番, -1:白の番

# --- 2. ひっくり返せるかチェックする関数（ここが心臓部！） ---
def check_flip(x, y, color, execute=False):
    # 8方向（上、下、左、右、斜め...）の移動量
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    flipped_stones = [] # ひっくり返る石リスト

    # 全8方向を調べる
    for dx, dy in directions:
        temp_flipped = []
        nx, ny = x + dx, y + dy
        
        # 盤面の範囲内で、相手の石がある間ずっと進む
        while 0 <= nx < 8 and 0 <= ny < 8 and st.session_state.board[ny][nx] == -color:
            temp_flipped.append((nx, ny))
            nx += dx
            ny += dy
        
        # 相手の石の後に、自分の石があればひっくり返す対象確定
        if 0 <= nx < 8 and 0 <= ny < 8 and st.session_state.board[ny][nx] == color:
            flipped_stones.extend(temp_flipped)

    # 実際にひっくり返すモードなら盤面を更新
    if execute:
        for fx, fy in flipped_stones:
            st.session_state.board[fy][fx] = color
        # 置いた場所にも石を置く
        st.session_state.board[y][x] = color
    
    return len(flipped_stones) # ひっくり返せる数を返す

# --- 3. プレイヤーのアクション ---
def place_stone(x, y):
    current_color = st.session_state.turn
    
    # 1. すでに石がある場所には置けない
    if st.session_state.board[y][x] != 0:
        st.warning("そこには置けません！")
        return
    
    # 2. ひっくり返せる石があるか確認
    flip_count = check_flip(x, y, current_color, execute=False)
    
    if flip_count > 0:
        # ひっくり返せるなら実行！
        check_flip(x, y, current_color, execute=True)
        st.session_state.turn *= -1 # 手番交代
        st.success("ナイス！")
    else:
        st.error("そこには置けません（相手を挟めません）")

# --- 4. 画面表示 ---
# ここで「黒・白」を「赤・青」という文字に変えます
if st.session_state.turn == 1:
    turn_str = "赤(🔴)の番です"
else:
    turn_str = "青(🔵)の番です"

st.subheader(turn_str)

# 盤面の表示ループ
for y in range(8):
    cols = st.columns(8)
    for x in range(8):
        stone = st.session_state.board[y][x]
        
        # ここで石の見た目を決めます
        label = "・"
        if stone == 1:
            label = "🔴" # 1なら赤
        elif stone == -1:
            label = "🔵" # -1なら青
        
        # ボタンを押した時の処理
        if cols[x].button(label, key=f"{x}-{y}"):
            place_stone(x, y)
            st.rerun()

# リセットボタン
st.write("---")
if st.button("ゲームをリセット"):
    del st.session_state.board
    del st.session_state.turn
    st.rerun()