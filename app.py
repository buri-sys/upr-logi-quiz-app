import streamlit as st
import random

# --- ページ設定 ---
st.set_page_config(
    page_title="UPR物流事業マスタークイズ", 
    page_icon="🚛",
    layout="wide"
)

# --- 1. 物流専門問題データセット（ネタ帳） ---
# ここに物流事業に特化した専門的な知識（約70個）を定義します。
# これをプログラムで拡張して300問以上のストックにします。

LOGISTICS_DATA = [
    # --- パレット・レンタルシステム (基礎・規格) ---
    {"c": "パレット規格", "q": "UPRが主力とする「T11型」パレットのサイズは？", "a": "1100×1100mm", "o": ["1200×1000mm", "1100×1100mm", "1200×800mm", "1400×1100mm"], "e": "JIS規格でも定められている、日本国内で最も汎用性の高いサイズです。"},
    {"c": "パレット素材", "q": "UPRのレンタルパレットで主流となっている「プラスチックパレット」の主な利点は？", "a": "耐久性と衛生面", "o": ["購入コストの安さ", "耐久性と衛生面", "修繕のしやすさ", "焼却時の熱量"], "e": "木製に比べて腐食やカビに強く、洗浄が可能で長寿命なためレンタルに適しています。"},
    {"c": "システム", "q": "UPRが提供する、パレットを複数の企業で共有・循環させる仕組みの名称は？", "a": "パレットプールシステム", "o": ["ワンウェイパレット", "パレットプールシステム", "クローズドシステム", "買取運用システム"], "e": "「標準化」と「共同利用」により、物流全体の効率化と環境負荷低減を実現します。"},
    {"c": "用語", "q": "パレットレンタルのメリットの一つ「オフバランス効果」とは何か？", "a": "資産計上が不要になること", "o": ["パレットが軽くなること", "資産計上が不要になること", "トラックの積載率向上", "倉庫の床面積削減"], "e": "自社資産として保有しないため、バランスシートのスリム化（ROA向上）に寄与します。"},
    {"c": "運用", "q": "レンタルパレットの返却やメンテナンスを行う拠点の通称は？", "a": "デポ (Depot)", "o": ["ポート", "デポ (Depot)", "ベース", "ターミナル"], "e": "全国各地にあるデポネットワークが、パレットプールの循環を支えています。"},
    {"c": "運用", "q": "パレット輸送において、フォークリフトの爪を差し込む穴の数が「4方向」にあるパレットの特徴は？", "a": "どの方向からも作業が可能", "o": ["強度が最も高い", "どの方向からも作業が可能", "長辺方向からのみ作業可能", "自動倉庫専用"], "e": "4方差しパレットは、狭い倉庫内やトラックへの積み込み時に取り回しが容易です。"},
    {"c": "運用", "q": "UPRが推奨する「一貫パレチゼーション」とはどのような輸送形態か？", "a": "発地から着地までパレットに載せたまま輸送する", "o": ["途中で何度も積み替える", "発地から着地までパレットに載せたまま輸送する", "パレットを使わず手積みする", "全て航空機で輸送する"], "e": "積み替え作業（手荷役）を無くすことで、労働時間削減と破損リスク低減を実現します。"},
    
    # --- 物流IoT・DXソリューション (専門) ---
    {"c": "IoT製品", "q": "UPRの「スマートパレット」に搭載されている識別タグの種類は？", "a": "アクティブRFIDタグ", "o": ["QRコード", "バーコード", "パッシブRFIDタグ", "アクティブRFIDタグ"], "e": "自ら電波を発信するアクティブタグにより、遠距離・多数一括読み取りが可能です。"},
    {"c": "IoT技術", "q": "UPRの追跡サービス「なんつい」が主に利用する通信網は？", "a": "携帯電話網 (LTE/LPWA)", "o": ["Wi-Fiのみ", "Bluetoothのみ", "携帯電話網 (LTE/LPWA)", "衛星通信のみ"], "e": "GPSで位置を測位し、携帯電話網を使ってデータをクラウドへ送信します。"},
    {"c": "IoTアプリ", "q": "スマホのカメラでパレット等の「丸い穴」や「隙間」を認識して数を数えるアプリは？", "a": "パレットファインダー", "o": ["カウントマスター", "パレットファインダー", "AIチェッカー", "ロジスカウター"], "e": "AI画像認識技術を用い、棚卸し業務の時間を大幅に削減します。"},
    {"c": "IoTサービス", "q": "国際物流において、コンテナ内部の温度や衝撃を監視するサービスは？", "a": "ワールドキーパー", "o": ["グローバルアイ", "ワールドキーパー", "オーシャンモニター", "海外なんつい"], "e": "国を跨ぐ輸送でも、リアルタイムに近い状態で貨物のステータスを可視化します。"},
    {"c": "IoT技術", "q": "HACCP対応パッケージ「UPR HACCP」が自動化する主な業務は？", "a": "温度記録の自動化", "o": ["トラックの配車", "温度記録の自動化", "従業員の勤怠管理", "在庫の自動発注"], "e": "食品衛生管理で必須となる温度記録をIoTセンサで自動化・帳票化します。"},
    {"c": "IoTソリューション", "q": "車両検知システムにおいて、車両ナンバーを読み取るために使われる技術は？", "a": "AI画像解析 (OCR)", "o": ["ETCセンサー", "地磁気センサー", "AI画像解析 (OCR)", "赤外線遮断センサー"], "e": "カメラ映像からナンバープレートをAIで解析し、入退場管理を行います。"},
    {"c": "IoT技術", "q": "物流IoTにおける「LPWA」通信の特徴として正しいものは？", "a": "省電力・長距離通信", "o": ["高速・大容量通信", "省電力・長距離通信", "短距離・高セキュリティ", "動画伝送に最適"], "e": "Low Power Wide Areaの略。電池駆動のIoTデバイスに適した通信規格です。"},

    # --- アシストスーツ (製品・仕様) ---
    {"c": "アシストスーツ", "q": "UPRのアシストスーツブランド「サポートジャケット」シリーズの主な機能は？", "a": "腰部負担の軽減", "o": ["腕力の増強", "脚力の強化", "腰部負担の軽減", "握力の補助"], "e": "「第二の背骨」のような機構で、前屈み姿勢や持ち上げ動作時の腰の負担を減らします。"},
    {"c": "製品名", "q": "サポートジャケットシリーズの中で、電力を使わない「パッシブ型」の代表的モデルは？", "a": "Bb+ PRO / FIT", "o": ["Ep+ ROBO", "Bb+ PRO / FIT", "Cyberdyne HAL", "Muscle Suit"], "e": "「Bb+（ビービープラス）」シリーズは、独自のマッスルベルトとボーンのみで効果を発揮します。"},
    {"c": "製品特徴", "q": "サポートジャケット「Ep+ ROBO」の特徴として正しいものは？", "a": "モーターによる動力補助がある", "o": ["電力を使わない", "モーターによる動力補助がある", "水中専用である", "医療機器である"], "e": "モーターとセンサーを搭載し、動きに合わせてアクティブに補助を行うハイブリッド型です。"},
    {"c": "活用現場", "q": "アシストスーツが物流現場で特に推奨される作業シーンは？", "a": "荷物の積み下ろし・ピッキング", "o": ["長距離運転", "事務作業", "荷物の積み下ろし・ピッキング", "フォークリフト操作"], "e": "中腰姿勢が続く作業や、重量物の持ち上げ頻度が高い現場で効果を発揮します。"},
    {"c": "構造", "q": "サポートジャケットBb+などが採用している「フォームナビ機能」の役割は？", "a": "良い姿勢（作業姿勢）へ誘導する", "o": ["強制的に筋肉を収縮させる", "良い姿勢（作業姿勢）へ誘導する", "体温を上昇させる", "心拍数を計測する"], "e": "腰への負担が少ない理想的な姿勢を保てるよう、ベルトの張力でサポートします。"},

    # --- 物流機器・マテハン (周辺機器) ---
    {"c": "マテハン", "q": "カゴ車とも呼ばれ、キャスター付きで荷物を運搬できる格子状の機器は？", "a": "ロールボックスパレット", "o": ["メッシュパレット", "ネスティングラック", "ロールボックスパレット", "ハンドリフト"], "e": "トラックへの積み込みや店舗納品で広く使われるレンタル機器の一つです。"},
    {"c": "マテハン", "q": "商品を立体的に保管でき、使用しない時は重ねて収納できるラックは？", "a": "ネスティングラック", "o": ["パレットラック", "ネスティングラック", "中量棚", "移動ラック"], "e": "「ネステナー」とも呼ばれ、倉庫の保管効率を柔軟に高めることができます。"},
    {"c": "マテハン", "q": "細かい部品やバラ物を入れて段積み保管できる金網状の容器は？", "a": "メッシュパレット", "o": ["ロールボックス", "メッシュパレット", "フレコンバッグ", "プラスチックコンテナ"], "e": "「パレティーナ」とも呼ばれ、強度があり内容物が見えるのが特徴です。"},
    {"c": "マテハン", "q": "倉庫内作業で、パレットを少しだけ持ち上げて手動で移動させる機器は？", "a": "ハンドパレットトラック", "o": ["フォークリフト", "ハンドパレットトラック", "台車", "コンベヤ"], "e": "免許不要で扱えるため、多くの物流現場に常備されています。"},
    
    # --- 業界トレンド・2024年問題 ---
    {"c": "業界課題", "q": "「物流2024年問題」の核心的な要因は何か？", "a": "ドライバーの時間外労働規制の適用", "o": ["燃料価格の高騰", "車両価格の上昇", "ドライバーの時間外労働規制の適用", "高速道路の速度制限緩和"], "e": "労働時間の制限により、従来の長距離輸送や手荷役作業の維持が困難になる問題です。"},
    {"c": "対策", "q": "2024年問題対策として、トラックの待ち時間を削減するためのUPRのソリューションは？", "a": "車両入退場管理システム", "o": ["ドライバーの増員", "車両入退場管理システム", "トラックの大型化", "倉庫の無人化"], "e": "受付や呼び出しをデジタル化し、待機時間の可視化と削減を図ります。"},
    {"c": "対策", "q": "「ホワイト物流」推進運動において推奨されている取り組みは？", "a": "パレット活用の推進", "o": ["手積みの推奨", "パレット活用の推進", "配送回数の増加", "翌日配送の義務化"], "e": "ドライバーの荷役負担を減らすため、パレット輸送への切り替えが推奨されています。"},
    {"c": "用語", "q": "物流において、帰り荷がなく空の状態でトラックが走ることを何というか？", "a": "空車走行（空荷走行）", "o": ["デッドラン", "空車走行（空荷走行）", "フリーラン", "エコドライブ"], "e": "物流効率化において、この空車走行をいかに減らすか（実車率の向上）が課題です。"},

    # --- 専門用語・詳細知識 ---
    {"c": "詳細知識", "q": "UPRのサポートジャケットBb+ FITの重量はおよそどのくらいか？", "a": "約0.6kg (600g)", "o": ["約3.0kg", "約0.6kg (600g)", "約5.0kg", "約100g"], "e": "非常に軽量で、衣服のように長時間着用できるのが特徴です。"},
    {"c": "詳細知識", "q": "RFIDタグにおいて、パレット等の金属や水分に影響されにくい周波数帯は？", "a": "UHF帯（920MHz帯）", "o": ["マイクロ波", "HF帯", "UHF帯（920MHz帯）", "LF帯"], "e": "物流分野のRFIDでは、通信距離と環境性能のバランスが良いUHF帯が主流です。"},
    {"c": "詳細知識", "q": "UPRが提供するカーシェア予約システムの、物流業界での主な用途は？", "a": "配送用車両の共同利用・管理", "o": ["観光バスの予約", "配送用車両の共同利用・管理", "個人のマイカー管理", "タクシー配車"], "e": "繁忙期に車両をシェアしたり、配送パートナー間で車両を融通する仕組みに活用されます。"},
    {"c": "詳細知識", "q": "パレットの「静荷重」とはどのような状態での耐荷重か？", "a": "平らな床に置いて動かさない状態", "o": ["フォークリフトで持ち上げた状態", "平らな床に置いて動かさない状態", "ラックに載せた状態", "輸送中の振動がある状態"], "e": "これに対し、持ち上げた状態は「動荷重」と呼びます。"},
    {"c": "詳細知識", "q": "レンタルパレットの紛失を防ぐために、契約企業が行うべき重要な管理は？", "a": "受払管理（移動履歴の記録）", "o": ["パレットの塗装", "受払管理（移動履歴の記録）", "パレットへの名前記入", "GPSの全数取り付け"], "e": "いつ、どこへ、何枚移動したかを記録することが、紛失防止の第一歩です。"},
    {"c": "詳細知識", "q": "UPRのアシストスーツ開発において重視されている「3要素」に含まれないものは？", "a": "完全自動化", "o": ["低価格", "軽量", "簡単装着", "完全自動化"], "e": "UPRは現場で導入しやすい「低価格・軽量・簡単」な製品開発を重視しています。"},
]

# --- 2. 問題生成ロジック（拡張版：300問以上のストック確保） ---
# 専門ネタからバリエーションを生成し、ストックを数倍にします。

def create_logistics_questions(base_list):
    """
    物流データから以下の5パターンを生成する
    1. 通常問題
    2. 逆引き問題
    3. 正誤問題 (True)
    4. 正誤問題 (False)
    5. 用語定義問題（Contextual）
    """
    groups = {}
    
    for i, item in enumerate(base_list):
        topic_id = f"topic_{i}"
        variations = []
        
        # 1. 通常問題
        variations.append({
            "type": "Normal",
            "category": item["c"],
            "question": item["q"],
            "answer": item["a"],
            "options": item["o"],
            "explanation": item["e"]
        })
        
        # 2. 逆引き問題（答えから質問を当てる）
        # 選択肢の生成：他の問題の質問文をランダムに持ってくる
        if item["a"] in item["o"]:
            other_qs = [x["q"] for x in base_list if x["q"] != item["q"]]
            if len(other_qs) >= 3:
                rev_opts = random.sample(other_qs, 3) + [item["q"]]
                random.shuffle(rev_opts)
                variations.append({
                    "type": "Reverse",
                    "category": f"{item['c']} (逆引)",
                    "question": f"物流用語や製品に関する質問です。\n答えが**「{item['a']}」**となる質問はどれ？",
                    "answer": item["q"],
                    "options": rev_opts,
                    "explanation": f"「{item['q']}」に対する答えが「{item['a']}」です。"
                })

        # 3. 正誤問題 (Trueパターン)
        variations.append({
            "type": "TF_True",
            "category": f"{item['c']} (正誤)",
            "question": f"【{item['c']}に関する正誤】\n次の記述は正しいか？\n「{item['q']}の正解は『{item['a']}』である。」",
            "answer": "正しい",
            "options": ["正しい", "誤り"],
            "explanation": item["e"]
        })

        # 4. 正誤問題 (Falseパターン)
        wrong_answers = [x for x in item["o"] if x != item["a"]]
        if wrong_answers:
            fake = random.choice(wrong_answers)
            variations.append({
                "type": "TF_False",
                "category": f"{item['c']} (正誤)",
                "question": f"【{item['c']}に関する正誤】\n次の記述は正しいか？\n「{item['q']}の正解は『{fake}』である。」",
                "answer": "誤り",
                "options": ["正しい", "誤り"],
                "explanation": f"いいえ、正しくは「{item['a']}」です。\n{item['e']}"
            })

        # 5. 用語定義/詳細問題（解説文を活用した穴埋め風）
        # 解説文の一部を使って問題を生成するメタな問題
        variations.append({
            "type": "Definition",
            "category": "知識確認",
            "question": f"UPRの物流事業において、\n『{item['e']}』\nという特徴を持つ用語・製品はどれ？",
            "answer": item["a"],
            "options": item["o"],
            "explanation": f"解説文の内容は「{item['a']}」の説明です。"
        })
            
        groups[topic_id] = variations
        
    return groups

# グループ化された問題データを生成
QUESTION_GROUPS = create_logistics_questions(LOGISTICS_DATA)

# ストック総数の計算（デバッグ用）
TOTAL_STOCK_COUNT = sum(len(v) for v in QUESTION_GROUPS.values())

# 1回のクイズの問題数
NUM_QUESTIONS_PER_QUIZ = 10 

# --- 3. Streamlit セッション管理 ---

def init_game():
    """ゲームの初期化処理"""
    st.session_state["score"] = 0
    st.session_state["current_q_index"] = 0
    st.session_state["finished"] = False
    st.session_state["answered"] = False 
    st.session_state["user_choice"] = None
    
    # --- 出題ロジック ---
    # 1. 全トピックIDを取得
    all_topic_ids = list(QUESTION_GROUPS.keys())
    
    # 2. その中からランダムに10個選ぶ（ネタ被りなし）
    selected_topic_ids = random.sample(all_topic_ids, min(len(all_topic_ids), NUM_QUESTIONS_PER_QUIZ))
    
    quiz_questions = []
    for tid in selected_topic_ids:
        # 3. 各トピックからランダムに1つのバリエーションを選ぶ
        variations = QUESTION_GROUPS[tid]
        chosen_q = random.choice(variations)
        quiz_questions.append(chosen_q)
    
    # 4. 出題順をシャッフル
    random.shuffle(quiz_questions)
    
    st.session_state["questions"] = quiz_questions

if "questions" not in st.session_state:
    init_game()

# --- 4. UI/デザイン ---

with st.sidebar:
    st.image("https://www.upr-net.co.jp/common/img/logo.png", width=120)
    st.markdown("## 🚛 UPR物流クイズ\n**(プロフェッショナル編)**")
    
    st.info(f"📚 現在の問題ストック: **{TOTAL_STOCK_COUNT} 問**")
    st.caption("UPRの物流事業・機器・DXソリューションに関する専門知識を問います。")
    
    if not st.session_state["finished"]:
        current = st.session_state["current_q_index"]
        total = len(st.session_state["questions"])
        
        st.subheader(f"Question {current + 1} / {total}")
        st.progress((current) / total if total > 0 else 0)
        st.metric("SCORE", f"{st.session_state['score']} 点")
        
    if st.button("🔄 最初からやり直す", key="restart_btn"):
        init_game()
        st.rerun()

# --- 5. メイン画面 ---

if st.session_state["finished"]:
    st.balloons()
    score = st.session_state["score"]
    total = len(st.session_state["questions"])
    
    st.markdown("<h1 style='color:#004098;'>結果発表</h1>", unsafe_allow_html=True)
    
    # スコア表示のデザイン
    col1, col2 = st.columns([1, 2])
    with col1:
        st.metric("最終スコア", f"{score} / {total}")
    with col2:
        if score == total:
            st.success("🏆 **物流マイスター認定！**\nUPRの事業知識は完璧です。")
        elif score >= total * 0.7:
            st.info("🚛 **優秀なロジスティクス担当者！**\n専門用語もよく理解されています。")
        else:
            st.warning("📦 **修行あるのみ！**\n物流用語や製品知識を復習しましょう。")
    
    st.markdown("---")
    if st.button("🔥 次の現場（問題）へ向かう", type="primary", use_container_width=True):
        init_game()
        st.rerun()

else:
    # 問題表示
    idx = st.session_state["current_q_index"]
    q_data = st.session_state["questions"][idx]
    
    # カテゴリバッジとタイプ表示
    # 物流らしい色使い（青、緑、オレンジ）
    cat_color = "#004098" # 基本Blue
    if "IoT" in q_data["category"]:
        cat_color = "#00897B" # Teal
    elif "アシスト" in q_data["category"]:
        cat_color = "#F57C00" # Orange
    elif "マテハン" in q_data["category"]:
        cat_color = "#5D4037" # Brown
        
    st.markdown(
        f"""
        <div style='margin-bottom:10px;'>
            <span style='background-color:{cat_color}; color:white; padding:4px 10px; border-radius:15px; font-weight:bold; font-size:0.85em;'>{q_data['category']}</span>
            <span style='color:#666; font-size:0.8em; margin-left:10px;'>Format: {q_data['type']}</span>
        </div>
        """, 
        unsafe_allow_html=True
    )
    
    st.markdown(f"### Q{idx + 1}. {q_data['question']}")
    
    st.markdown("---")

    # 選択肢ボタン
    choices_container = st.container()
    with choices_container:
        cols = st.columns(1)
        for i, option in enumerate(q_data["options"]):
            if not st.session_state["answered"]:
                if st.button(option, key=f"opt_{idx}_{i}", use_container_width=True):
                    # 正誤判定
                    is_correct = (option == q_data["answer"])
                    if is_correct:
                        st.session_state["score"] += 1
                    
                    st.session_state["user_choice"] = option
                    st.session_state["answered"] = True
                    st.rerun()
            else:
                st.button(option, key=f"opt_{idx}_{i}", use_container_width=True, disabled=True)

    # 回答後のフィードバック
    if st.session_state["answered"]:
        st.markdown("---")
        user_choice = st.session_state["user_choice"]
        
        if user_choice == q_data["answer"]:
            st.success(f"⭕ 正解！")
        else:
            st.error(f"❌ 不正解... （回答: {user_choice}）")
            
        st.markdown(f"##### 正解: **{q_data['answer']}**")
        st.info(f"💡 **専門解説:**\n{q_data['explanation']}")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # 次へボタン
        if idx + 1 >= len(st.session_state["questions"]):
            if st.button("結果を確認する ➡️", type="primary", use_container_width=True):
                st.session_state["finished"] = True
                st.rerun()
        else:
            if st.button("次の問題へ ➡️", type="primary", use_container_width=True):
                st.session_state["current_q_index"] += 1
                st.session_state["answered"] = False
                st.session_state["user_choice"] = None
                st.rerun()