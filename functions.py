from data import students, courses 
import json


def add_student():
    try:
      student_id=int(input("Öğrenci numarasını girin: "))
    except ValueError:
       print("Geçerli bir sayı değeri girin.")
       return
    if student_id <=0:
       print("Öğrenci numarası pozitif olmalı.")
       return
    if student_id in students["student_ids"]:
       print("Öğrenci zaten kayıtlı.")
       return 
    
    name =input("Öğrencinin ismini girin : ")
    if not name.strip():
      print("İsim boş bırakılamaz")
      return
      
    last_name=input("Öğrencininn soyismini girin : ")
    if not last_name.strip():
      print("Soyiism boş bırakılamaz")
      return
       
    departments=input("Bölümü girin:" )
    if not departments.strip():
        print("Bölüm bilgisi boş bırakılamaz")
        return
    enrolled_courses=[]
    grades={}
    students["student_ids"].append(student_id)
    students["name"].append(name)
    students["last_name"].append(last_name)
    students["departments"].append(departments)
    students["enrolled_courses"].append(enrolled_courses)
    students["grades"].append(grades)
    save_data()
    return students

def delete_student():
    try:
      student_id=int(input("Silmek istediğiniz öğrencinin numarasını girin:"))
    except ValueError:
       print("Geçerli bir sayı değeri girin.")
       return
    if student_id <=0:
       print("Öğrenci numarası pozitif olmalı")
       return
    if student_id not in students["student_ids"]:
       print("Öğrenci bulunamadı..")
       return
    else:
       index=students["student_ids"].index(student_id)  #yazdığımız numaranın indexini bulur.
       students["student_ids"].pop(index)
       students["name"].pop(index)
       students["last_name"].pop(index)
       students["departments"].pop(index)
       students["enrolled_courses"].pop(index)
       students["grades"].pop(index)
       save_data()
       return students

def update_student():
    try:
     student_id = int(input("Güncellenecek öğrenci numarası: "))
    except ValueError:
       print("Geçerli bir sayı değeri girin.")
       return
    if student_id <=0:
       print("Öğrenci numarası pozitif olmalı.")
       return
    if student_id not in students["student_ids"]:
       print("Öğrenci bulunamadı..")
    else:
       index=students["student_ids"].index(student_id)
       department_name=input("Yeni bölümün ismini girin:")
       if not department_name.strip():
          print("Bölüm adı boş bırakılamaz")
          return
       students["departments"][index]= department_name
       save_data()
       return students

def list_student():
   if len(students["name"]) == 0 :
      print("Henüz kayıt girilmemiş..")
      return

   for i in range(len(students["name"])):
      print("Student id:", students["student_ids"][i])
      print("Name:", students["name"][i])
      print("Last Name:", students["last_name"][i])
      print("Departments:", students["departments"][i])
      print("---------")

def fnum_student():
   try:
     student_id=int(input("Aradığınız öğrencinin numarasını girin:"))
   except ValueError:
      print("Geçerli bir sayı değeri girin")
      return
   if student_id <=0:
      print("Öğrenci numarası pozitif olmalı.")
      return
   if student_id not in students["student_ids"]:
      print("Öğrenci bulunamadı..")
      return

   index = students["student_ids"].index(student_id)
   print("Student_id:", students["student_ids"][index])
   print("Name:", students["name"][index])
   print("Last Name:", students["last_name"][index])
   print("Departments:", students["departments"][index])
   
def add_course():
   try:
     course_id=int(input("Eklemek istediğiniz dersin kodu :"))
   except ValueError:
      print("Geçerli bir sayı değeri girin.")
      return
   if course_id <=0:
      print("Ders kodu pozitif bir değer almalı.")
      return
   if course_id in courses["course_ids"]:
      print("Ders sisteme zaten kayıtlı")
      return
   else:   
      course_name=input("Kursun adı :")
      if not course_name.strip():
         print("Ders adı boş bırakılamaz..")
         return
      try:
        credits=int(input("ders kredisi:"))
      except ValueError:
         print("Geçerli bir sayı değeri girin.")
         return
      if credits <= 0 :
         print("Kredi sıfırdan büyük olmalı")
         return
     
      courses["course_ids"].append(course_id)
      courses["course_names"].append(course_name)
      courses["credits"].append(credits)
      save_data()
      return courses

def delete_course():
   try:
     course_id=int(input("Silmek istediğiniz dersin kodu:"))
   except ValueError:
      print("Geçerli bir sayı değeri girin.")
      return
   if course_id <=0:
         print("Ders kodu pozitif bir değer almalı.")
         return
   if course_id not in courses["course_ids"]:
      print("Ders bulunamadı..")
      return # fonktan çık

   for s in students["enrolled_courses"]: #Öğrenci kayıtlarından dersi sildik
      if course_id in s:
         s.remove(course_id)

   for s in students["grades"]:
      if course_id in s:
         s.pop(course_id)

   index=courses["course_ids"].index(course_id)  #ders sözlüğünden sildik
   courses["course_ids"].pop(index)
   courses["course_names"].pop(index)
   courses["credits"].pop(index)
   save_data()
   print("Ders başarıyla silindi")

def update_course():
   try:
     course_id=int(input("Güncellemek istediğiniz dersin kodu:"))
   except ValueError:
      print("Geçerli bir sayı değeri girin.")
      return
   if course_id <=0:
         print("Ders kodu pozitif bir değer almalı.")
         return
   if course_id not in courses["course_ids"]:
      print("Ders bulunamadı..")
   else:
     index=courses["course_ids"].index(course_id)
     course_name=input("Güncel isim:")
     if not course_name.strip():
        print("Ders adı boş bırakılamaz")
        return
     courses["course_names"][index]=course_name
     save_data()
     return courses

def list_courses():
   if len(courses["course_names"]) ==0:
      print("Liste boş")
      return

   for i in range(len(courses["course_names"])):
      print("Course id :" , courses["course_ids"][i] )
      print("Course Name :" , courses["course_names"][i] )
      print("Credits :" , courses["credits"][i] )
      print("*****")

def course_register(): 

   try:
     student_id=int(input("Aradığınız öğrencinin numarasını girin :"))
   except ValueError:
      print("Geçerli bir sayı değeri girin.")
      return
   if student_id <=0:
         print("Öğrenci numarası pozitif olmalı.")
         return
   if student_id not in students["student_ids"]:
      print("Öğrenci bulunamadı")
      return 
   else:
      print("Öğrenci bulundu..")
      index=students["student_ids"].index(student_id)
      try:
        course_id=int(input("Dersin kodunu girin:"))
      except ValueError:
         print("Geçerli bir sayı değeri girin.")
         return
      if course_id <=0:
         print("Ders kodu pozitif bir değer almalı.")
         return
      if course_id not in courses["course_ids"]:
         print("Ders bulunamadı")
         return
      
      if course_id in students["enrolled_courses"][index]:
        print("Ders zaten kayıtlı")
        return 
      students["enrolled_courses"][index].append(course_id)
      print("Ders kaydı tamamlandı")
      save_data()
      return students

def list_students_courses():
   try:
     student_id=int(input("Öğrenci numarasını girin:"))
   except ValueError:
      print("Geçerli bir sayı değeri girin.")
      return
   if student_id <=0:
         print("Öğrenci numarası pozitif bir değer almalı.")
         return
   if student_id not in students["student_ids"]:
      print("öğrenci bulunamadı")
      return
   index=students["student_ids"].index(student_id)
   coursess=students["enrolled_courses"][index] # öğrencinin aldığı ders kodları
   if not coursess:
      print("Öğrencinin kayıtlı olduğu ders bulunamadı..")
      return
   for c in coursess:
      course_index=courses["course_ids"].index(c)
      course_name=courses["course_names"][course_index]

      print(f"{c} - {course_name}")

def add_grade():
   try:
     student_id=int(input("Öğrenci numarasını girin :"))
   except ValueError:
      print("Geçerli bir sayı değeri girin.")
      return
   if student_id <=0:
         print("Öğrenci numarası pozitif bir değer almalı.")
         return
   if student_id not in students["student_ids"]:
      print("Öğrenci bulunamadı..")
      return
   try:
     course_id=int(input("ders kodunu girin:"))
   except ValueError:
      print("Geçerli bir sayı değeri girin.")
      return
   if course_id <=0:
      print("Ders kodu pozitif bir değer almalı.")
      return
   if course_id not in courses["course_ids"]:
      print("Ders bulunamadı..")
      return

   index=students["student_ids"].index(student_id)
   course=students["enrolled_courses"][index]
   if course_id not in course:
      print("Öğrenci bu derse kayıtlı değil..")
      return

   student_score=students["grades"][index]
   if course_id in student_score:
      print("Bu derse ait notlar zaten girilmiş")
      return 
   try:
     midterm=int(input("Vize notunu girin:"))
     final_exam=int(input("final notunu girin:"))
   except ValueError:
      print("Geçerli bir sayı değeri girin.")
      return
   result=calculate_grade(midterm,final_exam) #fonk çağırır 
   if result == False:
      return

   student_score[course_id] = {"midterm":midterm , "final_score":final_exam}
   print("Notlar başarıyla kaydedildi..")
   save_data()

def delete_grade():
   try:
     student_id=int(input("Öğrenci numarasını girin :"))
   except ValueError:
      print("Geçerli bir sayı değeri girin.")
      return
   if student_id <=0:
      print("Öğrenci numarası pozitif bir değer almalı.")
      return
   if student_id not in students["student_ids"]:
         print("Öğrenci bulunamadı..")
         return
   try:
     course_id=int(input("ders kodunu girin:"))
   except ValueError:
      print("Geçerli bir sayı değeri girin.")
      return 
   if course_id <=0:
      print("Ders kodu pozitif bir değer almalı.")
      return
   if course_id not in courses["course_ids"]:
      print("Ders bulunamadı..")
      return
   
   index=students["student_ids"].index(student_id)
   course=students["enrolled_courses"][index]
   if course_id not in course:
      print("Öğrenci bu derse kayıtlı değil..")
      return

   student_score=students["grades"][index]
   if course_id not in student_score:
         print("derse ait not bulunamadı")
         return 
   #silmek için 
   student_score.pop(course_id) #anahtar değeri vererek sileriz
   print("Notlar başarıyla silindi..")
   save_data()

def update_grade():
   try:
     student_id=int(input("öğrenci numarası:"))
   except ValueError:
      print("Geçerli bir sayı değeri girin")
      return
   if student_id <=0:
      print("Öğrenci numarası pozitif bir değer almalı.")
      return
   if student_id not in students["student_ids"]:
      print("Öğrenci sisteme kayıtlı değil..")
      return
   index=students["student_ids"].index(student_id)

   try:
     course_id=int(input("ders kodu:"))
   except ValueError:
      print("Geçerli bir sayı değeri girin.")
      return
   if course_id <=0:
      print("Ders kodu pozitif bir değer almalı.")
      return
   if course_id not in courses["course_ids"]:
      print("Ders bulunamadı..")
      return
   #öğrenci derse kayıtlı mı ?
   course=students["enrolled_courses"][index]
   if course_id not in course:
      print("Öğrenci derse kayıtlı değil..")
      return
   #Dersin notları girilmiş mi ?
   score=students["grades"][index]
   if course_id not in score:
      print("Bu derse ait not bulunamadı..")
      return
   
   #notları güncelle
   try:
     midterm=int(input("Vize notunu girin:"))
     final_score=int(input("final notunu girin:"))
   except ValueError:
      print("Geçerli bir sayı değeri girin")
      return
   
   result= calculate_grade(midterm,final_score)
   if result== False:
      return

   score[course_id]["midterm"] = midterm
   score[course_id]["final_score"] = final_score
   print("Notlar başarıyla güncellendi..")
   save_data()
 
def calculate_grade(midterm,final_score):
   if midterm < 0 or midterm > 100:
      print("not 0-100 arasında olmalı")
      return False
   if final_score <0 or final_score > 100:
      print("not hatalı")
      return False
   average_score=(midterm*0.4) + (final_score*0.6)
   if final_score >=50 and average_score >= 60:
       print("öğrenci başarılıdır")
   else:
      print("Başarısız")
   return True

def student_report():
   try:
     student_id=int(input("Öğrencinin numarasını girin:"))
   except ValueError:
      print("Geçerli bir sayı değeri girin.")
      return 
   if student_id <=0:
         print("Öğrenci numarası pozitif bir değer almalı.")
         return

   if student_id not in students["student_ids"]:
      print("Öğrenci bulunamadı..")
      return

   index=students["student_ids"].index(student_id)

   name=students["name"][index]
   last_name=students["last_name"][index]
   enrolled_courses=students["enrolled_courses"][index]
   student_grades=students["grades"][index]

   print(f"{name} {last_name}")
   print("-------------------")

   total_w_score = 0
   total_credits = 0


   for course_id in enrolled_courses:

      course_index =courses["course_ids"].index(course_id)
      course_name =courses["course_names"][course_index]
      credit=courses["credits"][course_index]

      if course_id not in student_grades:
         print(f"{course_name}: Henüz not girilmemiş.")
         continue

      midterm = student_grades[course_id]["midterm"]
      final_score = student_grades[course_id]["final_score"]
      average = (midterm * 0.4) + (final_score * 0.6)

      if final_score >= 50 and average >= 60:
         status = "Geçti"
      else:
         status = "Kaldı"

      print(f"{course_name}: Vize={midterm}, Final={final_score}, "
            f"Ortalama={average:.2f}, Durum={status}")

      total_w_score += average * credit
      total_credits += credit

   if total_credits > 0:
      general_average =total_w_score / total_credits
      print("---------------")
      print(f"Kredi ağırlıklı genel not ortalaması: {general_average:.2f}")
   else:
      print("Henüz notu girilmiş ders bulunmuyor.")







def save_data(): #Verileri json dosyasına kaydeder.
   
   data= { "students": students ,
           "courses" : courses
         }
   with open("data.json","w",encoding="utf-8") as file:
      json.dump(data,file,ensure_ascii=False,indent=4) 


def load_data():
    try:
        with open("data.json", "r", encoding="utf-8") as file:
            data = json.load(file)

        students.clear()
        students.update(data["students"])

        courses.clear()
        courses.update(data["courses"])

        # JSON anahtarlarını tekrar integer yapıyoruz.
        for grade in students["grades"]:
            converted_grades = {
                int(course_id): scores
                for course_id, scores in grade.items()
            }
            grade.clear()
            grade.update(converted_grades)

    except FileNotFoundError:
        print("Kayıt dosyası bulunamadı. Başlangıç verileri kullanılacak.")

    except json.JSONDecodeError:
        print("JSON dosyası boş veya bozuk. Veriler yüklenemedi.")

    except KeyError:
        print("JSON dosyasındaki veri yapısı hatalı.")

