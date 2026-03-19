from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3
import random
from datetime import datetime

app = Flask(__name__)
CORS(app)

DATABASE = 'whatif.db'

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            category TEXT,
            created_at TEXT NOT NULL
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS answers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question_id INTEGER NOT NULL,
            text TEXT NOT NULL,
            author TEXT DEFAULT '匿名用户',
            likes INTEGER DEFAULT 0,
            created_at TEXT NOT NULL,
            FOREIGN KEY (question_id) REFERENCES questions(id)
        )
    ''')
    
    cursor.execute('SELECT COUNT(*) FROM questions')
    if cursor.fetchone()[0] == 0:
        seed_questions = [
            # 幻想类 (1-20)
            ("如果人可以飞，世界会怎样？", "幻想"),
            ("如果可以隐形一小时，你会做什么？", "幻想"),
            ("如果可以拥有一种超能力，你想要什么？", "幻想"),
            ("如果可以做一天的任何人，你想成为谁？", "幻想"),
            ("如果可以时间暂停5分钟，你会用来做什么？", "幻想"),
            ("如果全世界都在睡，只有你醒着，世界会怎样？", "幻想"),
            ("如果明天地球爆炸，你最想带走什么？", "幻想"),
            ("如果人类突然消失，你会成为地球的新主人吗？", "幻想"),
            ("如果可以实现一个愿望，你会许什么？", "幻想"),
            ("如果可以穿越到任意时空，你会去哪里？", "幻想"),
            ("如果有一个按钮能改变过去，你会按吗？", "幻想"),
            ("如果可以召唤任何神话生物，你会选什么？", "幻想"),
            ("如果明天出现平行世界的你，你会对他说什么？", "幻想"),
            ("如果可以变成任何物体一秒，你会选择变成什么？", "幻想"),
            ("如果可以听懂动物说话，哪个动物的八卦最让你好奇？", "幻想"),
            ("如果明天醒来你有了读心术，你会先听谁的心声？", "幻想"),
            ("如果可以进入任何电影世界，你会选择哪部电影？", "幻想"),
            ("如果有人送你一只会说话的神龙，你会给它取什么名字？", "幻想"),
            ("如果可以控制天气，你最想让明天是什么天气？", "幻想"),
            ("如果有一个魔法盒子可以变出任何东西，你最想变出什么？", "幻想"),
            
            # 哲学类 (21-40)
            ("如果记忆可以删除，你最想忘记什么？", "哲学"),
            ("如果明天是世界末日，今天你会怎么度过？", "哲学"),
            ("如果能和未来的自己对话，你会问什么？", "哲学"),
            ("如果人生是一场游戏，你觉得自己在哪个段位？", "哲学"),
            ("如果生命只剩下24小时，你会后悔没做什么？", "哲学"),
            ("如果成功和快乐只能选一个，你会选哪个？", "哲学"),
            ("如果可以和一个陌生人对视30秒，你会想什么？", "哲学"),
            ("如果你的影子会说话，它会如何评价你？", "哲学"),
            ("如果有一天你失忆了，你会希望别人告诉你什么？", "哲学"),
            ("如果人生是一本书，你的书名会是什么？", "哲学"),
            ("如果有来世，你想成为什么？", "哲学"),
            ("如果善恶有报是假的，你为什么还要善良？", "哲学"),
            ("如果你能改变自己的一件事，会是什么？", "哲学"),
            ("如果生命没有意义，你如何定义自己的意义？", "哲学"),
            ("如果明天所有人类都会消失，只有你存活，你怎么办？", "哲学"),
            ("如果可以选择永生或平凡地活到80岁，你选哪个？", "哲学"),
            ("如果你能听到全世界每个人的心声，这个世界会怎样？", "哲学"),
            ("如果失去记忆才能快乐，你还愿意保留记忆吗？", "哲学"),
            ("如果人生可以重来，你会做出不同的选择吗？", "哲学"),
            ("如果死亡不是终点，灵魂会去哪里？", "哲学"),
            
            # 生活类 (41-60)
            ("如果明天多出25小时，你用来做什么？", "生活"),
            ("如果明天你突然中了1亿大奖，你会怎么花？", "生活"),
            ("如果能选择任何人做邻居，你会选谁？", "生活"),
            ("如果能回到大学时代，你会做出不同的选择吗？", "生活"),
            ("如果可以实现财务自由，你会继续工作还是退休？", "生活"),
            ("如果明天不用上班，你想做什么？", "生活"),
            ("如果可以免费旅游任何一个地方，你最想去哪？", "生活"),
            ("如果中了彩票头奖，你第一件事做什么？", "生活"),
            ("如果你能和明星当一天朋友，你会选谁？", "生活"),
            ("如果明天就要辞职，你会对老板说什么？", "生活"),
            ("如果可以免费学一门乐器，你会选什么？", "生活"),
            ("如果你的宠物会说话，它会怎么评价你？", "生活"),
            ("如果可以免费住一周总统套房，你会带谁一起去？", "生活"),
            ("如果明天开始不用做饭，你最想吃什么？", "生活"),
            ("如果可以免费换一辆车，你最想要什么车？", "生活"),
            ("如果你的手机永远有电，你最想玩什么？", "生活"),
            ("如果可以免费获得任何美食，你会选什么？", "生活"),
            ("如果可以免费装修你的家，你会选什么风格？", "生活"),
            ("如果明天不用送孩子上学，你想睡到几点？", "生活"),
            ("如果可以免费看任何演唱会，你会选谁的？", "生活"),
            
            # 趣味类 (61-80)
            ("如果动物会说话，哪个最让你好奇？", "趣味"),
            ("如果能变成任何动物，你会选择变成什么？", "趣味"),
            ("如果明天起床发现自己变成了异性，你第一反应是什么？", "趣味"),
            ("如果可以和动漫人物做朋友，你选谁？", "趣味"),
            ("如果明天你会获得一种动物的能力，是什么？", "趣味"),
            ("如果可以和卡通人物共进午餐，你选谁？", "趣味"),
            ("如果你变成了一只蚂蚁，你觉得蚁群会怎么看你？", "趣味"),
            ("如果明天你突然变成了透明人，你第一件事做什么？", "趣味"),
            ("如果可以拥有一个宝可梦，你会选哪只？", "趣味"),
            ("如果可以变成超级英雄，你最想要什么超能力？", "趣味"),
            ("如果明天醒来你变小了100倍，世界会怎样？", "趣味"),
            ("如果你能和外星人成为朋友，你想问他什么？", "趣味"),
            ("如果明天开始所有人都和你说反话，你怎么办？", "趣味"),
            ("如果可以拥有电影里的任意道具，你选什么？", "趣味"),
            ("如果你变成了一本书，你希望是什么类型的书？", "趣味"),
            ("如果明天所有人都变成猫，你会怎么办？", "趣味"),
            ("如果可以有一只会飞的汽车，你最想开去哪里？", "趣味"),
            ("如果可以变成植物，你想变成什么花？", "趣味"),
            ("如果你能和历史名人视频通话，你打给谁？", "趣味"),
            ("如果明天开始你说的话都会变成现实，你第一句说什么？", "趣味"),
            
            # 科学类 (81-100)
            ("如果手机突然消失一周，世界会怎样？", "科技"),
            ("如果世界上没有互联网，人们会怎样生活？", "科技"),
            ("如果可以瞬间传送，你最想去哪里？", "科技"),
            ("如果人工智能取代了所有工作，人类做什么？", "科技"),
            ("如果能发明一样东西，你会发明什么？", "科技"),
            ("如果可以实现远程传送实物，你最想传送什么？", "科技"),
            ("如果明天科技可以让盲人看见世界，会发生什么？", "科技"),
            ("如果人类可以冬眠100年，醒来后你想看什么？", "科技"),
            ("如果可以实现脑机接口，你最想连接什么？", "科技"),
            ("如果虚拟现实和现实无法区分，你会更喜欢哪个？", "科技"),
            ("如果机器人取代了所有体力劳动，人类的价值在哪？", "科技"),
            ("如果明天人类移民火星，需要带什么？", "科技"),
            ("如果可以实现任意门，你最想去哪里？", "科技"),
            ("如果AI能写诗，你认为机器写的诗算不算诗？", "科技"),
            ("如果量子传送成为现实，会产生什么伦理问题？", "科技"),
            ("如果全息投影普及了，你最想用它做什么？", "科技"),
            ("如果自动驾驶完全取代了人类驾驶，世界会怎样？", "科技"),
            ("如果3D打印可以打印食物，你最想打印什么菜？", "科技"),
            ("如果人类能用意念控制一切，你最想控制什么？", "科技"),
            ("如果时间旅行成为可能，你最想改变什么历史事件？", "科技"),
            
            # 社会类 (101-120)
            ("如果世界上没有金钱存在，社会会怎样？", "社会"),
            ("如果所有人都说真话，世界会怎样？", "社会"),
            ("如果可以重新设计教育制度，你会怎么改？", "社会"),
            ("如果没有了隐私，世界会怎样？", "社会"),
            ("如果所有人都平等了，这个世界会变得更好吗？", "社会"),
            ("如果可以给全世界的人发一条消息，你会说什么？", "社会"),
            ("如果可以选择一个世界级领导人，你会选谁？", "社会"),
            ("如果世界上只有一个国家，会发生什么？", "社会"),
            ("如果贫富差距消失了，你认为社会会更好吗？", "社会"),
            ("如果法律不再存在，人们会怎样生活？", "社会"),
            ("如果可以给每个孩子免费教育，世界会怎样？", "社会"),
            ("如果所有人都遵守交通规则，城市会变成什么样？", "社会"),
            ("如果世界上没有战争，人类会将精力用于何处？", "社会"),
            ("如果每个人都能免费获得食物和住所，会发生什么？", "社会"),
            ("如果可以投票决定世界统一使用的语言，你会选什么？", "社会"),
            ("如果没有了社交媒体，人们会变得更快乐吗？", "社会"),
            ("如果所有工作都被机器人取代，人类如何体现价值？", "社会"),
            ("如果可以给地球所有资源重新分配，你会怎么分？", "社会"),
            ("如果法律允许克隆人类，这个世界会怎样？", "社会"),
            ("如果每个人都必须公开自己的财产，社会会怎样？", "社会"),
        ]
        
        for text, category in seed_questions:
            cursor.execute(
                'INSERT INTO questions (text, category, created_at) VALUES (?, ?, ?)',
                (text, category, datetime.now().isoformat())
            )
        
        conn.commit()
    
    conn.close()
    print('Database initialized!')

@app.route('/api/random-question')
def get_random_question():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM questions ORDER BY RANDOM() LIMIT 1')
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return jsonify(dict(row))
    return jsonify({'error': 'No questions'}), 404

@app.route('/api/questions')
def get_all_questions():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM questions ORDER BY created_at DESC')
    questions = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(questions)

@app.route('/api/questions/<int:question_id>')
def get_question(question_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM questions WHERE id = ?', (question_id,))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return jsonify(dict(row))
    return jsonify({'error': 'Question not found'}), 404

@app.route('/api/questions/<int:question_id>/answers')
def get_answers(question_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        'SELECT * FROM answers WHERE question_id = ? ORDER BY likes DESC, created_at DESC',
        (question_id,)
    )
    answers = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(answers)

@app.route('/api/answers', methods=['POST'])
def create_answer():
    data = request.get_json()
    question_id = data.get('question_id')
    text = data.get('text')
    author = data.get('author', '匿名用户')
    
    if not question_id or not text:
        return jsonify({'error': 'Missing required fields'}), 400
    
    if len(text) > 280:
        return jsonify({'error': 'Answer too long (max 280 characters)'}), 400
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO answers (question_id, text, author, created_at) VALUES (?, ?, ?, ?)',
        (question_id, text, author, datetime.now().isoformat())
    )
    answer_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return jsonify({'id': answer_id, 'text': text, 'author': author, 'likes': 0}), 201

@app.route('/api/answers/<int:answer_id>/like', methods=['POST'])
def like_answer(answer_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('UPDATE answers SET likes = likes + 1 WHERE id = ?', (answer_id,))
    conn.commit()
    cursor.execute('SELECT likes FROM answers WHERE id = ?', (answer_id,))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return jsonify({'likes': row[0]})
    return jsonify({'error': 'Answer not found'}), 404

@app.route('/api/stats')
def get_stats():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM questions')
    questions_count = cursor.fetchone()[0]
    cursor.execute('SELECT COUNT(*) FROM answers')
    answers_count = cursor.fetchone()[0]
    cursor.execute('SELECT SUM(likes) FROM answers')
    total_likes = cursor.fetchone()[0] or 0
    conn.close()
    
    return jsonify({
        'questions': questions_count,
        'answers': answers_count,
        'likes': total_likes
    })

@app.route('/health')
def health():
    return jsonify({'status': 'ok', 'service': 'whatif-api'})

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
