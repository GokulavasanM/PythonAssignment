import mysql.connector
import threading
import time


#coding1

db= mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="Vasan@5972",
    database="vasan"
)
if db.is_connected():
    table = db.cursor()
    query = "insert into students(empid,empname,empmobile,empgmail,empdepartment,empdartmentid,empgenderid,empgender,empsalary,emplocation) values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
    values = (70, "levon",9836847638, "levon@gmail.com", "HR",101,1,"male",45000,"banglore")
    query = "update students set empmobile=%s where empid=%s"
    values = (9876543215, 70)
    query = "delete from employee where empid=%s"
    values = (70,)
    table.execute(query, values)
    db.commit()
    table.execute("select * from employee")
    tables = table.fetchall()
    # for row in tables:
    #     print(row)

#coding2

class activity:
    def studying(self):
        print("studying")
        time.sleep(3)
    def exercising(self):
        print("exercising")
        time.sleep(2)
    def playing(self):
        print("playing")
        time.sleep(4)

a=activity()
study=(threading.Thread(target=a.studying))
exercis=(threading.Thread(target=a.exercising))
play=(threading.Thread(target=a.playing))

study.start()
exercis.start()
play.start()

study.join()
exercis.join()
play.join()

print("thread 1 completed")
print("thread 2 completed")
print("thread 3 completed")

#coding3



def downloadfile1():
    print("Downloading file 1...")
    time.sleep(3)
    print("File 1 downloaded successfully")

def downloadfile2():
    print("Downloading file 2...")
    time.sleep(2)
    print("File 2 downloaded successfully")

def downloadfile3():
    print("Downloading file 3...")
    time.sleep(4)
    print("File 3 downloaded successfully")


t1 = threading.Thread(target=downloadfile1)
t2 = threading.Thread(target=downloadfile2)
t3 = threading.Thread(target=downloadfile3)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("All downloads completed!")


