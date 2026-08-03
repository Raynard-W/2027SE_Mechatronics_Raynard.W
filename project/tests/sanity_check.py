from PiicoDev_Unified import create_unified_i2c

i2c = create_unified_i2c()
print("I2C devices found:", [hex(a) for a in i2c.scan()])
