from pyswip import Prolog
import re

prolog = Prolog()
prolog.consult("knowledge_base.pl")


def grandparent(match):
    gm = match.group(1).strip()
    gf = match.group(2).strip()
    person = match.group(3).strip()
    query = f"grandparent('{gm}', '{gf}', '{person}')"
    result = list(prolog.query(query))
    if result:
        return f"Да, {gm} и {gf} являются бабушкой и дедушкой {person}."
    else:
        return f"Нет, {gm} и {gf} не являются бабушкой и дедушкой {person}."


def siblings(match):
    sib = match.group(1).strip()
    person = match.group(2).strip()
    query = f"siblings('{sib}', '{person}')"
    result = list(prolog.query(query))
    if result:
        return f"Да, {sib} является братом/сестрой {person}."
    else:
        return f"Нет, {sib} не является братом/сестрой {person}."


def age(match):
    person = match.group(1).strip()
    query = f"age('{person}', Age)"
    result = list(prolog.query(query))
    if result:
        return f"Возраст {person}: {result[0]['Age']} лет."
    else:
        return f"Не удалось определить возраст {person}."


def ancentor(match):
    anc = match.group(1).strip()
    person = match.group(2).strip()
    query = f"ancestor('{anc}', '{person}')"
    result = list(prolog.query(query))
    if result:
        return f"Да, {anc} является предком {person}."
    else:
        return f"Нет, {anc} не является предком {person}."


def descendant(match):
    des = match.group(1).strip()
    person = match.group(2).strip()
    query = f"descendant('{des}', '{person}')"
    result = list(prolog.query(query))
    if result:
        return f"Да, {des} является потомком {person}."
    else:
        return f"Нет, {des} не является потомком {person}."


def when_became_parent(match):
    person = match.group(1).strip()
    query = f"when_became_parent('{person}', Age)"
    result = list(prolog.query(query))
    if result[0]["Age"] != 0:
        return f"{person} стал(a) родителем в {result[0]['Age']} лет."
    else:
        return f"{person} не является родителем."


def nephew(match):
    nep = match.group(1).strip()
    person = match.group(2).strip()
    query = f"nephew('{nep}', '{person}')"
    result = list(prolog.query(query))
    if result:
        return f"Да, {nep} является тетей/дядей {person}."
    else:
        return f"Нет, {nep} не является тетей/дядей {person}."


def stepsiblings(match):
    sib = match.group(1).strip()
    person = match.group(2).strip()
    query = f"stepsiblings('{sib}', '{person}')"
    result = list(prolog.query(query))
    if result:
        return f"Да, {sib} является сводным братом/сестрой {person}."
    else:
        return f"Нет, {sib} не является сводным братом/сестрой {person}."


def siblings_amount(match):
    person = match.group(1).strip()
    query = f"siblings_amount('{person}', Am)"
    result = list(prolog.query(query))
    if result:
        return f"{person} имеет {result[0]['Am']} братьев и сестер."
    else:
        return f"неизвестно количество братьев и сестер {person}."


def children_amount(match):
    person = match.group(1).strip()
    query = f"children_amount('{person}', Am)"
    result = list(prolog.query(query))
    if result:
        return f"{person} имеет {result[0]['Am']} детей."
    else:
        return f"неизвестно количество детей {person}."


def married(match):
    person = match.group(1).strip()
    query = f"married('{person}')"
    result = list(prolog.query(query))
    if result:
        return f"Да, {person} в браке сейчас."
    else:
        return f"Нет, {person} в браке из жизни."


def still_alive(match):
    person = match.group(1).strip()
    query = f"still_alive('{person}')"
    result = list(prolog.query(query))
    if result:
        return f"Да, {person} жив(а) сейчас."
    else:
        return f"Нет, {person} уже ушёл(а) из жизни."


def answer_question(req):
    for pattern, func in patterns.items():
        match = re.match(
            pattern, req, re.IGNORECASE
        )  # Добавлен флаг для игнорирования регистра
        if match:
            return func(match)
    return "Вопрос не распознан."


def main():
    print("Примеры запросов к базе знаний:")
    for i in requests:
        print(i)
    while True:
        req = input(">> ")
        answer = answer_question(req)
        print("Ответ:", answer)


requests = {
    "Являются ли natasha и valera бабушкой и дедушкой david?",
    "Является ли seva братом/сестрой david?",
    "Сколько лет david?",
    "Является ли valera предком david?",
    "Является ли david потомком valera?",
    "Когда lena стала родителем?",
    "Является ли walter_white тетей/дядей met?",
    "Является ли angelina сводным братом/сестрой david?",
    "Сколько братьев и сестер у david?",
    "Сколько детей у lena?",
    "Жива ли сейчас david?",
    "В браке ли сейчас lena?",
}

patterns = {
    r"Являются ли (.+) и (.+) бабушкой и дедушкой (.+)\?": grandparent,
    r"Является ли (.+) братом/сестрой (.+)\?": siblings,
    r"Сколько лет (.+)\?": age,
    r"Является ли (.+) предком (.+)\?": ancentor,
    r"Является ли (.+) потомком (.+) ??": descendant,
    r"Когда (.+) стала родителем\?": when_became_parent,
    r"Является ли (.+) тетей/дядей (.+)\?": nephew,
    r"Является ли (.+) сводным братом/сестрой (.+)\?": stepsiblings,
    r"Сколько братьев и сестер у (.+)\?": siblings_amount,
    r"Сколько детей у (.+)\?": children_amount,
    r"Жива ли сейчас (.+)\?": still_alive,
    r"В браке ли сейчас (.+)\?": married,
}

main()
