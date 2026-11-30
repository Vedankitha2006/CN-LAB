

def crcDivision(data, generator):
    data = list(data)
    genLen = len(generator)

    for i in range(len(data) - genLen + 1):
        if data[i] == '1':
            for j in range(genLen):
                data[i + j] = (
                    '0' if data[i + j] == generator[j] else '1'
                )

    return ''.join(data)


# Read generator polynomial
generator = input("Enter the generation polynomial:\n")

print("Generator polynomial is CRC-CCITT:", generator)

# Read original message
message = input("Enter the message:\n")

msgLen = len(message)
genLen = len(generator)

# Append zeros to the message
temp = message + '0' * (genLen - 1)

print("\nMessage polynomial appended with zeros:")
print(temp)

# Perform CRC division
remainder = crcDivision(temp, generator)

# Extract checksum
checksum = remainder[-(genLen - 1):]

print("Checksum (remainder):")
print(checksum)

# Append checksum to original message
transmitted = message + checksum

print("\nMessage with checksum appended:")
print(transmitted)

# Receive the transmitted message
received = input("Enter the received message:\n")

# Perform CRC checking
result = crcDivision(received, generator)

# Check remainder
if '1' not in result[-(genLen - 1):]:
    print("Received polynomial is error-free")
else:
    print("Received polynomial contains error")
