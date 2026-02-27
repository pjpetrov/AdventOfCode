input = '''Sensor at x=3988693, y=3986119: closest beacon is at x=3979063, y=3856315
Sensor at x=1129181, y=241785: closest beacon is at x=1973630, y=-98830
Sensor at x=2761889, y=2453622: closest beacon is at x=2803715, y=2643139
Sensor at x=3805407, y=3099635: closest beacon is at x=3744251, y=2600851
Sensor at x=3835655, y=3999745: closest beacon is at x=3979063, y=3856315
Sensor at x=3468377, y=3661078: closest beacon is at x=3979063, y=3856315
Sensor at x=1807102, y=3829998: closest beacon is at x=2445544, y=3467698
Sensor at x=2774374, y=551040: closest beacon is at x=1973630, y=-98830
Sensor at x=2004588, y=2577348: closest beacon is at x=2803715, y=2643139
Sensor at x=2949255, y=3611925: closest beacon is at x=2445544, y=3467698
Sensor at x=2645982, y=3991988: closest beacon is at x=2445544, y=3467698
Sensor at x=3444780, y=2880445: closest beacon is at x=3744251, y=2600851
Sensor at x=3926452, y=2231046: closest beacon is at x=3744251, y=2600851
Sensor at x=3052632, y=2882560: closest beacon is at x=2803715, y=2643139
Sensor at x=3994992, y=2720288: closest beacon is at x=3744251, y=2600851
Sensor at x=3368581, y=1443706: closest beacon is at x=3744251, y=2600851
Sensor at x=2161363, y=1856161: closest beacon is at x=1163688, y=2000000
Sensor at x=3994153, y=3414445: closest beacon is at x=3979063, y=3856315
Sensor at x=2541906, y=2965730: closest beacon is at x=2803715, y=2643139
Sensor at x=600169, y=3131140: closest beacon is at x=1163688, y=2000000
Sensor at x=163617, y=1082438: closest beacon is at x=1163688, y=2000000
Sensor at x=3728368, y=140105: closest beacon is at x=3732654, y=-724773
Sensor at x=1187681, y=2105247: closest beacon is at x=1163688, y=2000000
Sensor at x=2327144, y=3342616: closest beacon is at x=2445544, y=3467698'''

input2 = '''Sensor at x=2, y=18: closest beacon is at x=-2, y=15
Sensor at x=9, y=16: closest beacon is at x=10, y=16
Sensor at x=13, y=2: closest beacon is at x=15, y=3
Sensor at x=12, y=14: closest beacon is at x=10, y=16
Sensor at x=10, y=20: closest beacon is at x=10, y=16
Sensor at x=14, y=17: closest beacon is at x=10, y=16
Sensor at x=8, y=7: closest beacon is at x=2, y=10
Sensor at x=2, y=0: closest beacon is at x=2, y=10
Sensor at x=0, y=11: closest beacon is at x=2, y=10
Sensor at x=20, y=14: closest beacon is at x=25, y=17
Sensor at x=17, y=20: closest beacon is at x=21, y=22
Sensor at x=16, y=7: closest beacon is at x=15, y=3
Sensor at x=14, y=3: closest beacon is at x=15, y=3
Sensor at x=20, y=1: closest beacon is at x=15, y=3'''

import parse

plot = {}
sensors = []

def drawPlot(target):
    offsetX = -20
    offsetY = -20
    for y in range(50):
        line = str('{:02d}'.format(y + offsetY))
        for x in range(100):
            if (x + offsetX, y + offsetY) in target:
                line += target[(x + offsetX, y + offsetY)]
            else:
                line += '.'
        print(line)

class Sensor():
    def __init__(self, sx, sy, distance):
        self.distance = distance
        self.right = (sx + distance, sy)
        self.left = (sx - distance, sy)
        self.top = (sx, sy - distance)
        self.bottom = (sx, sy + distance)
        self.p = {}
        self.x = sx
        self.y = sy


    def yieldDiagonal(self, startX, startY, endX, endY):
        diffX = endX - startX
        diffY = endY - startY

        assert(abs(diffX) == abs(diffY))

        signX = int(diffX / abs(diffX))
        signY = int(diffY / abs(diffY))

        result = []
        for i in range(1, abs(diffX) + 1):
            x = startX + i * signX
            y = startY + i * signY
            result.append((x,y))
            self.p[(x,y)] = '#'
        return result

    def testPoint(self, x, y, sens):
        #print(x, y)
        for sensor in sens:
            if sensor.isPointCovered(x,y):
                return False
        return True

    def test(self, distance, sensors):
        right = (self.x + distance, self.y)
        left = (self.x - distance, self.y)
        top = (self.x, self.y - distance)
        bottom = (self.x, self.y + distance)

        self.p[left] = '#'
        self.p[right] = '#'
        self.p[top] = '#'
        self.p[bottom] = '#'

        all = [top, left, right, bottom]
        all += self.yieldDiagonal(*top, *left)
        all += self.yieldDiagonal(*left, *bottom) 
        all += self.yieldDiagonal(*bottom, *right)
        all += self.yieldDiagonal(*right, *top)
        #if self.distance == 3:
        #    drawPlot(self.p)
        for x,y in all:
            if self.testPoint(x,y, sensors):
                yield x,y
        yield None, None
    
    def isPointCovered(self, x, y):
        yDiff = abs(y - self.y)
        xDiff = abs(x - self.x)

        if xDiff <= self.distance - yDiff:
            return True
        return False

#def drawFillForDistance(sx, sy, distance, target):
#    print(distance)
#    for i in range(distance):
#        drawForDistance(sx, sy, i + 1, target) 
 
def addSensor(sx, sy, bx, by):
    distance = abs(sx - bx) + abs(sy - by)
    sensor = Sensor(sx, sy, distance)
    sensors.append(sensor)
    #plot.update(sensor.coverage)

def testSensors():
    for sensor in sensors:
        for x,y in sensor.test(sensor.distance + 1, sensors):
          if x != None:
            if x >= 0 and y >= 0 and x <= 4000000 and y <= 4000000:
            #if x > 0 and y > 0 and x <= 20 and y <= 20:
                print("Candidate:", x, y)
                print("FOUND!")
                break
            

def drawPoints(sx, sy, bx, by):
    plot[(sx, sy)] = 'S'
    plot[(bx, by)] = 'B'

# Fill plot
for line in input.splitlines():
    print(line)
    res = parse.parse("Sensor at x={}, y={}: closest beacon is at x={}, y={}", line)
    addSensor(*[int(x) for x in res.fixed])

# Add sensors to plot
for line in input.splitlines():
    res = parse.parse("Sensor at x={}, y={}: closest beacon is at x={}, y={}", line)
    drawPoints(*[int(x) for x in res.fixed])

testSensors()

def isCovered(x, y):
    highestDistance = -1
    for sensor in sensors:
        res = sensor.isPointCovered(x, y)
        if highestDistance < res:
            highestDistance = res
    return highestDistance

