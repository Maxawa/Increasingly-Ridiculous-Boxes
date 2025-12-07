import random
boxes = [False, False, False]
prizeLocation = random.randint(0,2)
boxes[prizeLocation] = True
print(boxes)
#great it picked the true box, now we start making statements
statementsLeft = ["N"]
statementsMid = ["N"]
statementsRight = ["N"]
statements = [statementsLeft, statementsMid, statementsRight]
statements[prizeLocation][0] = "C"
#we represent statements in the form of a context-free language
# N: Box without prize, C: Box with prize
# Tn : Box n is true,    Fn: Box n is false
# TODO: Figure out the rules for what can and cannot be replaced
#finalize statements
basicContains = "This box contains the prize"
basicNotContains = "This box does not contain the prize"
#play the game
maxLeft = len(max(statementsLeft, key=len))
maxMid = len(max(statementsMid, key=len))
maxRight = len(max(statementsRight, key=len))
print("Rules: \n At least one box contains only true statements \n At least one box contains only false statements \n Only one box has the prize in it")
print("Box 1:" + maxLeft * " " +  "Box 2:" + maxMid * " "  +  "Box 3:" + maxRight * " ")
#some annoying arranging
printlines = [""] * max(len(statementsLeft), len(statementsMid), len(statementsRight))
for i in range(len(statementsLeft)):
    printlines[i] += statementsLeft[i]
    printlines[i] += (maxLeft - len(statementsLeft[i]) + 5) * " "

for i in range(len(statementsMid)):
    printlines[i] += (5 + maxLeft - len(printlines[i])) * " "#if previous box didnt have a statement here, make sure this box's statements are placed correctly
    printlines[i] += statementsMid[i]
    printlines[i] += (maxLeft - len(statementsMid[i]) + 5) * " "

for i in range(len(statementsRight)):
    printlines[i] += (10 + maxLeft + maxMid - len(printlines[i])) * " " #if previous box didnt have a statement here, make sure this box's statements are placed correctly
    printlines[i] += statementsRight[i]
    printlines[i] += (maxLeft - len(statementsRight[i]) + 5) * " "

for line in printlines:
    print(line)