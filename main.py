import os
from operator import eq

CNT = [str(i).encode() for i in range(100)]


def main():
    name = os.listdir('/input')[0]
    data = open('/input/' + name, 'rb').read().rstrip(b'\r\n')
    out = bytearray()
    if data:
        s = data[:1000]
        e = sum(map(eq, s, s[1:]))
        if e == 0:
            a = int.from_bytes(data, 'little')
            if b'\x00' not in (a ^ (a >> 8)).to_bytes(len(data), 'little')[:-1]:
                out = bytearray(b'1' * (2 * len(data)))
                out[0::2] = data
                open('/output/' + name[:-3] + '.out', 'wb').write(out)
                return
        elif e == len(s) - 1 and data == data[:1] * len(data):
            open('/output/' + name[:-3] + '.out', 'wb').write(
                data[:1] + str(len(data)).encode())
            return
        prev = data[0]
        cnt = 0
        app = out.append
        ext = out.extend
        for c in data:
            if c == prev:
                cnt += 1
            else:
                app(prev)
                if cnt < 10:
                    app(48 + cnt)
                elif cnt < 100:
                    ext(CNT[cnt])
                else:
                    ext(str(cnt).encode())
                prev = c
                cnt = 1
        app(prev)
        if cnt < 10:
            app(48 + cnt)
        elif cnt < 100:
            ext(CNT[cnt])
        else:
            ext(str(cnt).encode())
    open('/output/' + name[:-3] + '.out', 'wb').write(out)


main()
