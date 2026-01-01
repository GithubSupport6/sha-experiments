import struct

class SHA256:
    def __init__(self):
        # Инициализация констант (первые 32 бита дробных частей квадратных корней первых 8 простых чисел)
        self.H = [
            0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
            0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19
        ]

        # Инициализация констант раунда K (кубические корни первых 64 простых чисел)
        self.K = [
            0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
            0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
            0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
            0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
            0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
            0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
            0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
            0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2
        ]

    def zero(self):
        self.H = [
            0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
            0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19
        ]

        # Инициализация констант раунда K (кубические корни первых 64 простых чисел)
        self.K = [
            0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
            0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
            0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
            0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
            0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
            0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
            0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
            0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2
        ]

    def rotate(self, x, n):
        """Циклический сдвиг вправо (Right Rotate)"""
        """100 -> 010 ; 001 -> 100"""
        return ((x >> n) | (x << (32 - n))) & 0xFFFFFFFF


    def padding(self, msg):
        bytes = bytearray(msg, 'utf-8')
        bytes.append(0x80)
        length = len(msg) * 8
        while (len(bytes) * 8) % 512 != 448:
            bytes.append(0x00)
        bytes += length.to_bytes(8, byteorder='big')
        return bytes

    def schedule(self, block512b):
        w = [0] * 64
        i = 0
        print("Len 512:")
        print(len(block512b))
        for blockStart32 in range(0, len(block512b), 4):
            block32b = block512b[blockStart32 : blockStart32 + 4]
            print(len(block32b))
            w[i] = block32b[0] << 24 | block32b[1] << 16 | block32b[2] << 8 | block32b[3]
            i+=1

        print(w)

        for j in range(16, 64):
            s0 = (self.rotate(w[j-15], 7) ^ self.rotate(w[j-15], 18) ^ (w[j-15] >> 3)) & 0xFFFFFFFF
            s1 = (self.rotate(w[j-2], 17) ^ self.rotate(w[j-2], 19) ^ (w[j-2] >> 10)) & 0xFFFFFFFF
            # Новое слово зависит от четырех предыдущих в разных позициях
            #print(f'New int {(result[j-16] + s0 + result[j-7] + s1) & 0xFFFFFFFF}')
            #print(f' j = {j}')
            w[j] = (w[j-16] + s0 + w[j-7] + s1) & 0xFFFFFFFF
        return w

    def compress(self, w):
        a = self.H[0]
        b = self.H[1]
        c = self.H[2]
        d = self.H[3]
        e = self.H[4]
        f = self.H[5]
        g = self.H[6]
        h = self.H[7]

        for index in range(len(w)):
            e0 = (self.rotate(a,2) ^ self.rotate(a,13) ^ self.rotate(a,22))
            Ma = (a & b) ^ (a & c) ^ (b & c) # самый частый бит
            t2 = (e0 + Ma) & 0xFFFFFFFF
            e1 = (self.rotate(e, 6) ^ self.rotate(e, 11) ^ self.rotate(e, 25))
            Ch = (e & f) ^ ((~e) & g) # ~ if condition
            t1 = (h + e1 + Ch + self.K[index] + w[index]) & 0xFFFFFFFF

            h = g
            g = f
            f = e
            e = (d + t1) & 0xFFFFFFFF
            d = c
            c = b
            b = a
            a = (t1 + t2) & 0xFFFFFFFF

        self.H[0] = (self.H[0] + a) & 0xFFFFFFFF
        self.H[1] = (self.H[1] + b) & 0xFFFFFFFF
        self.H[2] = (self.H[2] + c) & 0xFFFFFFFF
        self.H[3] = (self.H[3] + d) & 0xFFFFFFFF
        self.H[4] = (self.H[4] + e) & 0xFFFFFFFF
        self.H[5] = (self.H[5] + f) & 0xFFFFFFFF
        self.H[6] = (self.H[6] + g) & 0xFFFFFFFF
        self.H[7] = (self.H[7] + h) & 0xFFFFFFFF


    def to_hash(self, data):
        print(data)
        result = ""
        for integer in data:
            result += f'{integer:08x}'
            #unpacked = integer.to_bytes(4, byteorder='big')
            #print(f'{bin(unpacked[0])}{bin(unpacked[1])}{bin(unpacked[2])}{bin(unpacked[3])}')
            #result += chr(unpacked[0])
            #result += chr(unpacked[1])
            #result += chr(unpacked[2])
            #result += chr(unpacked[3])
        return result

    def hash(self, msg):
        self.zero()
        bytes = self.padding(msg)
        print(f'After padding: {bytes}')
        hashed_bytes = []
        for blockStart in range(0, len(bytes), 64):
            block512b = bytes[blockStart : blockStart + 64]
            print(f'block512b : {block512b}')

            w = self.schedule(block512b)
            print(f'After scheduling: {w}')

            self.compress(w)
            print(f'After step {blockStart / 64}: {blockStart}')

        compressed = [self.H[0] , self.H[1] , self.H[2] , self.H[3] , self.H[4] , self.H[5] , self.H[6] , self.H[7]]
        return self.to_hash(compressed)

# Тестирование ручной реализации
if __name__ == "__main__":
    my_sha = SHA256()
    input_str = "Hello, world!"
    print(f"Custom:  {my_sha.hash(input_str)}")

    # Сверка с эталоном
    import hashlib
    std_hash = hashlib.sha256(input_str.encode('utf-8')).hexdigest()
    print(f"Hashlib: {std_hash}")