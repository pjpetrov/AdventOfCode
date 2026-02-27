input = '''Monkey 0:
  Starting items: 75, 75, 98, 97, 79, 97, 64
  Operation: new = old * 13
  Test: divisible by 19
    If true: throw to monkey 2
    If false: throw to monkey 7

Monkey 1:
  Starting items: 50, 99, 80, 84, 65, 95
  Operation: new = old + 2
  Test: divisible by 3
    If true: throw to monkey 4
    If false: throw to monkey 5

Monkey 2:
  Starting items: 96, 74, 68, 96, 56, 71, 75, 53
  Operation: new = old + 1
  Test: divisible by 11
    If true: throw to monkey 7
    If false: throw to monkey 3

Monkey 3:
  Starting items: 83, 96, 86, 58, 92
  Operation: new = old + 8
  Test: divisible by 17
    If true: throw to monkey 6
    If false: throw to monkey 1

Monkey 4:
  Starting items: 99
  Operation: new = old * old
  Test: divisible by 5
    If true: throw to monkey 0
    If false: throw to monkey 5

Monkey 5:
  Starting items: 60, 54, 83
  Operation: new = old + 4
  Test: divisible by 2
    If true: throw to monkey 2
    If false: throw to monkey 0

Monkey 6:
  Starting items: 77, 67
  Operation: new = old * 17
  Test: divisible by 13
    If true: throw to monkey 4
    If false: throw to monkey 1

Monkey 7:
  Starting items: 95, 65, 58, 76
  Operation: new = old + 5
  Test: divisible by 7
    If true: throw to monkey 3
    If false: throw to monkey 6'''

input2 = '''Monkey 0:
  Starting items: 79, 98
  Operation: new = old * 19
  Test: divisible by 23
    If true: throw to monkey 2
    If false: throw to monkey 3

Monkey 1:
  Starting items: 54, 65, 75, 74
  Operation: new = old + 6
  Test: divisible by 19
    If true: throw to monkey 2
    If false: throw to monkey 0

Monkey 2:
  Starting items: 79, 60, 97
  Operation: new = old * old
  Test: divisible by 13
    If true: throw to monkey 1
    If false: throw to monkey 3

Monkey 3:
  Starting items: 74
  Operation: new = old + 3
  Test: divisible by 17
    If true: throw to monkey 0
    If false: throw to monkey 1'''

import parse

class Monkey:
    def __init__(self, monkeyPool, id, items, operation, testNumber, testTrueMonkey, testFalseMonkey):
        self.monkeyPool = monkeyPool
        self.id = id
        self.items = [int(x) for x in items.split(', ')]
        self.operation = operation.split(' ')
        self.testNumber = int(testNumber)
        self.testTrueMonkey = testTrueMonkey
        self.testFalseMonkey = testFalseMonkey
        self.inspectedItems = 0
        self.mod = 0

    def do(self):
        for item in self.items:
            self.inspectedItems += 1
            worry = self.evaluate(item)
            #worry = int(worry / 3)
            #print(str(item) + " -> " + str(worry))
            monkeyToThrowTo = None
            worry %= self.mod
            if worry % self.testNumber == 0:
                monkeyToThrowTo = self.testTrueMonkey
            else:
                monkeyToThrowTo = self.testFalseMonkey

            self.monkeyPool[monkeyToThrowTo].items.append(worry)
        self.items = []

    def evaluate(self, item):
        op = self.operation[1]
        operand1 = item
        if self.operation[0] != 'old':
            operand1 = int(self.operation[0])
        operand2 = item
        if self.operation[2] != 'old':
            operand2 = int(self.operation[2])
        if op == '+':
            return operand1 + operand2
        elif op == '*':
            return operand1 * operand2

    def state(self):
        return self.inspectedItems

def parseMonkey(monkeyString, monkeyPool):
    vals = parse.parse('''Monkey {}:
  Starting items: {}
  Operation: new = {}
  Test: divisible by {}
    If true: throw to monkey {}
    If false: throw to monkey {}''', monkeyString)

    return Monkey(monkeyPool, *vals.fixed)
    

monkeys = {}

for monkeyString in input.split('\n\n'):
    monkey = parseMonkey(monkeyString, monkeys)
    assert(monkey.id not in monkeys)
    monkeys[monkey.id] = monkey

mod = 1
for monkey in monkeys.values():
    mod *= monkey.testNumber

for monkey in monkeys.values():
    monkey.mod = mod

monkeyStates = []

def doRound(round):
    prevState = []
    state = []
    for monkeyId in sorted(monkeys.keys()):
        monkey = monkeys[monkeyId]
        prevState.append(monkey.state())
        monkey.do()
        state.append(monkey.state())

    diff = []
    for i in range(len(state)):
        diff.append(state[i] - prevState[i])
    state = tuple(diff)
    if state not in monkeyStates:
        print(round, state)
    monkeyStates.append(state)


for round in range(10000):
    doRound(round)
    print("round:",round)
    #print(monkeyStates)
    

inspectors = sorted([x.inspectedItems for x in monkeys.values()])
print(inspectors)
print(inspectors.pop() * inspectors.pop())

