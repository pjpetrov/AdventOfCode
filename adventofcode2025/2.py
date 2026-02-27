
input = """11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124"""

input = '''16100064-16192119,2117697596-2117933551,1-21,9999936269-10000072423,1770-2452,389429-427594,46633-66991,877764826-877930156,880869-991984,18943-26512,7216-9427,825-1162,581490-647864,2736-3909,39327886-39455605,430759-454012,1178-1741,219779-244138,77641-97923,1975994465-1976192503,3486612-3602532,277-378,418-690,74704280-74781349,3915-5717,665312-740273,69386294-69487574,2176846-2268755,26-45,372340114-372408052,7996502103-7996658803,7762107-7787125,48-64,4432420-4462711,130854-178173,87-115,244511-360206,69-86'''

x = input.replace('\n', '')

ranges = []
for i in x.split(','):
  ranges.append(i.split('-'))


def is_pattern(value, max):
    div = 10
    while div < value:
        current = value
        sequence = current % div
        matched = True
        matched_times = 0
        while current > 0:
            next_seq = (current) % div
            if (next_seq < div / 10 or sequence < div / 10) and current < div:
                matched = False
                break

#            print(value, "div:", div, "c:", current, "s:", sequence, "ns:",next_seq)

            if next_seq != sequence:
                matched = False
                break

            matched_times += 1
            if max != 0 and matched_times > max:
                matched = False
                break 
            current = current // div

        if matched:
            return True
        div *= 10
    return False
            



sum = 0
for r in ranges:
    for i in range(int(r[0]), int(r[1]) + 1):
        if is_pattern(i, 0):
            sum += i
            print(i)


print(sum)
