
def crcDivision(data, generator, dataLen, genLen):
    data = list(data)

    for i in range(dataLen - genLen + 1):
        if data[i] == '1':
            for j in range(genLen):
                if data[i + j] == generator[j]:
                    data[i + j] = '0'
                else:
                    data[i + j] = '1'

    return ''.join(data)


generator = input("Enter the generation polynomial:\n")
genLen = len(generator)

print("Generator polynomial is CRC-CCITT:", generator)

message = input("Enter the message:\n")
msgLen = len(message)

# Append zeros to the message
temp = message + '0' * (genLen - 1)

print("\nMessage polynomial appended with zeros:")
print(temp)

# Perform CRC division
temp = crcDivision(temp, generator, len(temp), genLen)

# Extract checksum
checksum = temp[msgLen:]

print("Checksum (remainder):")
print(checksum)

# Append checksum to original message
message = message + checksum

print("\nMessage with checksum appended:")
print(message)

# Receive the transmitted message
received = input("Enter the received message:\n")

# Perform CRC checking
temp = crcDivision(received, generator, len(received), genLen)

# Check remainder
remainder = temp[-(genLen - 1):]

if '1' not in remainder:
    print("Received polynomial is error-free")
else:
    print("Received polynomial contains error")
