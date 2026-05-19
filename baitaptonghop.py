patient_name = str (input ("nhập họ và tên bênh nhân : "))
birth_date = int( input("nhập tuổi bệnh nhân :")) 
sick_day = int ( input("nhập số ngày bị bệnh :")) 
body_temperature = float (input ("nhiệt độ cơ thể :"))
examination_costs = float ( input ("nhập chi phí khám ")) 

# tên không được để trống 
if not patient_name : 
    print("tên không được để trống ")
    exit()
    
# Năm sinh phải nằm trong khoảng hợp lệ (1900 → năm hiện tại)
if  1900 <= birth_date <= 2016 :
    print("năm sinh hợp lệ ")
else :
    print("năm sinh không hợp lệ ") 
    
    
# Số ngày bị bệnh ≥ 0 
if sick_day >= 0 : 
    print("số ngày bệnh hợp lệ ") 
else :
    print("số ngày không hợp lệ ")    
    
# Nhiệt độ nằm trong khoảng 30 → 45°C     
if  30 <= body_temperature  <= 45 :
    print("nhiệt độ hợp lệ ")
else :
    print("nhiệt độ  không hợp lệ ") 
    
    
# Chi phí khám > 0 
if examination_costs > 0 :
        print("chi phí khám  hợp lệ ")
else :
    print("chi phí khám  không hợp lệ ") 
    
    
    


    
    
    
   
    