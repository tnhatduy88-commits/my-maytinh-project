def phep_cong(x,y):
  return x + y 
  
def phep_tru(x,y):
  return x - y 

while True: 
  print("máy tính") 
  print("1.phép cộng") 
  print("2.phép trừ") 
  print("3.thoát")
  
  luachoan = input("chọn chức năng (1/2/3):") 
  
  if luachoan == "3":
    break 
  if luachoan == "1" or luachoan == "2":
    num1 = int(input("nhập số thứ nhất: ")) 
    num2 = int(input("nhập số thứ hai: ")) 
  
  if luachoan == "1":
    print("kết quả phép cộng:", phep_cong(num1,num2))
  elif luachoan == "2": 
    print("kết quả phép trừ:", phep_tru(num1,num2))
  else: 
    print("không hợp lệ") 
# Copyright (C) 2026 [Lâm Chí Dũng] 
