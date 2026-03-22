





                


# __init__  المباني الافتراضي

#__del__ هو الهادم الذي يتم استدعاؤه تلقائياً عند تدمير الكائن أو إزالته من الذاكرة.

#الباني (Constructor) ==> هو دالة خاصة في الكلاس يتم استدعائها تلقائيا عند انشاء كائن من الكلاس
# Initialize 


#الهادم (Destructor) ==> هو دالة خاصة في الكلاس يتم استدعائها تلقائيا عند حذف كائن من الكلاس
'''''الوظيفة: تحرير الموارد، إغلاق الكلاس، أو إغلاق تخصيص الذاكرة (Memory Cleanup).
الاستدعاء: يتم استدعائها تلقائيا عندما يرجع كائن عن الطرق 
(Scope) أو عند حذف كائن
الخصائص: لا يقبل وسائط، ولا يرجع قيمة، ويوجد هادم واحد فقط الكلاس. '''
#__init__ هو المباني الافتراضي لتهيئة الكائن عند إنشائه
# __del__ هو الهادم الذي يتم استدعاؤه تلقائياً عند تدمير الكائن أو إزالته من الذاكرة. 

"""1. المباني (Constructor) - __init__
الوظيفة: يتم استدعاؤه تلقائياً عند إنشاء كائن (Instance) جديد من فئة (Class). يُستخدم لتهيئة خصائص الكائن (Attributes).
الصيغة: def __init__(self, ...):
مثال: """


class Member:

    user_number = 0
    all_members = []

    @classmethod
    def show_users_count(cls):
        print(f"we have {len(cls.all_members)} members in our system")



    def __init__(self, first_name,middle_name, last_name, age ,phone , address , email , salary , job_title , company_name):
        
        self.first_name = first_name
        self.middle_name = middle_name
        self.last_name = last_name
        self.age = age
        self.phone = phone
        self.address = address
        self.email = email
        self.salary = salary
        self.job_title = job_title
        self.company_name = company_name


member_one = Member("Ahmed","mohnd", "Ali", 25, "0123456789", "Cairo", "ahmed@example.com", 5000, "Software Engineer", "TechCorp")
member_two = Member("Fatima","ghs", "Mohamed", 30, "0123456788", "Alexandria", "fatima@example.com", 6000, "Data Analyst", "DataTech")
member_three = Member("Omar", "asd","Hassan", 35, "0123456787", "Giza", "omar@example.com", 7000, "Project Manager", "ProjectPro")

print(member_one.first_name , member_one.middle_name , member_one.last_name , member_one.age , member_one.phone , member_one.address , member_one.email , member_one.salary , member_one.job_title , member_one.company_name)
print(member_two.first_name)
print(member_three.first_name)

print(member_one.__dict__)