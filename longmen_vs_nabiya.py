import random
import time
NAGATO_MAX_HP = 120
NABIYA_MAX_HP = 100
NAGATO_ATTACK_DICE = 4
NAGATO_DEFEND_DICE = 3
NABIYA_ATTACK_DICE = 4
NABIYA_DEFEND_DICE = 3
SPECIAL_ATTACK_DAMAGE = 30
CRITICAL_HIT_THRESHOLD = 18 #暴击阀值
# 任务一：显示角色状态
def display_status(character_name, current_hp, max_hp):
    """打印格式: 【角色名】HP: 当前血量 / 最大血量"""
    print(f"[{character_name}]:{current_hp}/{max_hp}")
    pass
# 任务二：掷骰子
def roll_dice(num_dice):
    """用while循环，模拟掷N个骰子，返回总点数"""
    total_points = 0
    count = 0
    while count < num_dice:
        total_points += random.randint(1, 6)
        count += 1
    return total_points
# 任务三：选择长门的行动
def choose_nagato_action(nagato_hp, nabiya_hp):
    #HP<30则防御(`'defend'`)，娜比娅HP<20则用特殊技能(`'special'`)，否则炮击(`'attack'`)。
    if nagato_hp < 30:
        return 'defend'
    elif nabiya_hp < 20:
        return 'special'
    else:
        return 'attack'
# 任务四：计算攻击伤害
def calculate_attack_damage(num_dice):
    """调用 roll_dice() 函数来计算伤害"""
    return roll_dice(num_dice)
# 任务五：计算防御值
def calculate_defense_value(num_dice):
    """调用 roll_dice() 函数来计算防御值"""
    # 在这里写你的代码
    return roll_dice(num_dice)
# 任务六：检查是否暴击 (BIG SEVEN)
def check_critical_hit(base_damage):
    """如果伤害 >= 18，返回 True，否则返回 False"""
    # 在这里写你的代码
    if base_damage >= CRITICAL_HIT_THRESHOLD:
        return True
    else:
        return False
# 任务七：娜比娅的AI行动
def nabiya_ai_action(nabiya_hp):
    """如果娜比娅HP <= 40，返回 'defend'，否则返回 'attack'"""
    # 在这里写你的代码
    if nabiya_hp <= 40:
        return 'defend'
    else:
        return 'attack'
# 任务八：核心战斗循环
def main_battle_loop():
    """
    这是最重要的部分！请根据下面的注释步骤来完成。
    适当的编写输出来说明战斗发生了什么，比如：
    print("长门：「感受BIG SEVEN的威力吧！」")
    print("💥「BIG SEVEN」触发！伤害翻倍！")
    """
    # 1. 初始化长门和娜比娅的HP，以及双方的防御值
    nagato_hp = NAGATO_MAX_HP
    nabiya_hp = NABIYA_MAX_HP
    nagato_defense_bonus = 0
    nabiya_defense_bonus = 0
    turn = 1
    # 2. 编写 while 循环，在双方都存活时继续战斗
    # 注意，不需要你编写选择行动的代码，只需要编写行动后的逻辑即可
    while nabiya_hp > 0 and nagato_hp > 0:
        print(f"第{turn}回合")
        display_status("长门",nagato_hp ,NAGATO_MAX_HP )
        display_status("娜比娅", nabiya_hp, NABIYA_MAX_HP)
        print(f"长门的第{turn}回合")
        action = choose_nagato_action(nagato_hp, nabiya_hp)
        if action == "attack":
            attack_point = calculate_attack_damage(NAGATO_ATTACK_DICE)
            if check_critical_hit(attack_point):
                attack_point *= 2
                print("超绝暴击！！！")
            rattack_point = attack_point - nabiya_defense_bonus
            if rattack_point < 0:
                rattack_point = 0
            nabiya_hp -= rattack_point
            if nabiya_hp < 0:
                nabiya_hp = 0
            print(f"长门对娜比娅造成了{rattack_point}点伤害,娜比娅剩余{nabiya_hp}点血量\n")
        elif action == "defend":
            nagato_defense_bonus = calculate_defense_value(NAGATO_DEFEND_DICE)
            print("安如磐石")
        else:
            if roll_dice(1) >=4:
                nabiya_hp -= 30
                print("八百万神之力！！！")
            else:
                print("What can I say,暴击out.")
        if nabiya_hp == 0:
            print("模拟结束")
            break
        time.sleep(1)
        print(f"娜比娅的第{turn}回合")
        aiaction = nabiya_ai_action(nabiya_hp)
        if aiaction == "attack":
            aiattack = calculate_attack_damage(NABIYA_ATTACK_DICE)
            raiattack = aiattack - nagato_defense_bonus
            if raiattack < 0:
                raiattack = 0
            nagato_hp -= raiattack
            if nagato_hp == 0:
                nagato_hp = 0
            print(f"娜比娅对长门娅造成了{raiattack}点伤害,长门剩余{nagato_hp}点血量")
        else:
            nabiya_defense_bonus = calculate_defense_value(NABIYA_DEFEND_DICE)
            print(f"人机防御,超绝{nabiya_defense_bonus}点盾")
        if nagato_hp <= 0:
            print("模拟结束")
            break
        turn += 1
        nabiya_defense_bonus = 0
        nagato_defense_bonus = 0
        time.sleep(1)