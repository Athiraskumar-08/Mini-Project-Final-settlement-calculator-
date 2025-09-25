
class final_settlement:


    # adding basic details of the employee

    def details(self,emp_name,emp_id,grade,DOJ,DOL):     

        self.grade = grade    

        self.DOL = DOL

        self.DOJ = DOJ

        print("Employee details added successfully")

        file = open("final_pay_slip.txt","w")

        file.write("emp_name : "+emp_name+"                 " + "emp_id : " + str(emp_id) +"                 " + "Grade : " + str(grade) + "\n")

        file.write("DOJ:  " + DOJ + "                  " + "DOL : " + DOL + "\n")

        file.write("-------------------------------------------------------------------------\n\n")

        file.close()
 

    # adding details of payment to the employee

    def payments(self,leave_taken,nhd,bonus_percent,shift,working_days,exgratia):

    # salary

        # basic pay is given according to the grade of employees

        basic_pay = [98000,75000,40000,25000,10000]

        for i in range(6):

            if self.grade == i+1:

                basic = basic_pay[i]

        self.basic = basic
        
        # child education allowance,leave travel allowance and house rent allowance granted for grade 1 and 2. Eg 1000 and 6000 respectively
        # leave travel allowance is for anual vacations

        Dol = self.DOL.split("-")           # ['16', '7', '25']

        dol = [int(i) for i in Dol]

        salary = basic

        allowance = {}

        if self.grade == 1 or self.grade == 2 :
           
            allowance["chi_a"] = 1000           # child education allowance

            allowance["hra"] = 12000            # house rent allowance

            if dol[1] == 12:

                allowance["lta"] = 5000         # leave travel allowance
  

            shift = shift.upper()

            if shift == "N":

               allowance["sha"] = 500 * working_days        

        da = 0

        for i in allowance:

                da = da + allowance[i]

        salary = basic + da

        self.salary = salary

    # leave_encash and National holiday allowance

        # leave balance is calculated for each quarter. For 12 leaves per annuam 4 leaves assigened for each quarter

        Dol = self.DOL.split("-")           # ['16', '7', '25']

        dol = [int(i) for i in Dol]

        import math

        quarter = math.ceil(dol[1]/4)

        earned_leave = quarter * 4 - leave_taken

        # basic pay varies according to the number of days in that month
        # doble pay for working on national holidays

        if dol[1] in ["01","03","05","07","08","10","12"]:

            leave_encash = earned_leave * basic / 31

            nha = nhd * basic / 31

        elif dol[1] == 2:

            leave_encash = earned_leave * basic / 28

            nha = nhd * basic / 28

        else:

            leave_encash = earned_leave * basic / 30

            nha = nhd * basic / 30
    
    # gratuity is given for those employee who serves 1650 days in the company.
    # gratuity = (last drawn salay x total period of serive x 15/26)
    # total period : any completed service more than 6 months rounded as 1 year.

        Doj = self.DOJ.split("-")

        doj = [int(i) for i in Doj]

        from datetime import date

        d1 = date(doj[2], doj[1], doj[0])

        d2 = date(dol[2], dol[1], dol[0])

        no_days = (d2 - d1).days

        if no_days >= 1650:

            period = no_days // 365 

            days_left = no_days % 365

            if days_left > 181:             # 6 months is 181 days

                period += 1

        gratuity = round(salary * period * 15/26,2)

    # bonus

        if dol[1] >= 9 :

            bonus = salary * bonus_percent/100 * 12

        else:

            bonus = 0

        payment = salary + leave_encash + nha + bonus + gratuity + exgratia

        self.payment = payment

        print("Payment details added successfully")

        file = open("final_pay_slip.txt","a")

        file.write("        PAYMENTS        \n\n")

        file.write("Basic Pay       : " + str(basic)+"\n"+"DA              : "+str(da)+"\n")

        file.write("Bonus           : "+str(bonus)+"\n"+"Gratuity        : "+str(gratuity)+"\n")

        file.write("NHA             : "+str(nha) + "\n" + "Leave Encashment: "+str(leave_encash)+"\n"+"Exgratia        : "+str(exgratia)+"\n")

        file.write("--------------------------------------------------------------------------\n")

        file.write("Total           :"+str(payment) + "\n\n")

        file.close()
    #  Deduction 

    def deductions(self,asset_value,days_recovery,pfp,adv,other_ded):

    # notice pay: 90 days notice period

        notice_pay = days_recovery * self.basic

    # company assets

        # asset_value

    # pf   percetage of pf contributuion- pfp

        pf = self.salary * pfp/100

    # advance/loan

        deduction = notice_pay + asset_value + pf + adv + other_ded

        self.deduction = deduction

        print("Deduction details added successfully.")

        file = open("final_pay_slip.txt","a")

        file.write("        DEDUCTIONS        \n\n")

        file.write("PF               : " + str(pf) + "\n" + "Notice Pay       : " + str(notice_pay) + "\n")

        file.write("advance          : " + str(adv) + "\n" + "Asset Recovery   : " + str(asset_value) + "\n" + "Other Deductions : " + str(other_ded))

        file.write("\n-------------------------------------------------------------------------\n")

        file.write("Total            : " + str(deduction)+"\n")

    def final_pay (self):

        final_pay = round(self.payment - self.deduction,2)

        file = open("final_pay_slip.txt","a")

        file.write("\n-------------------------------------------------------------------------\n")

        file.write("\n" + "     Net Pay : "+"RS "+ str(final_pay))

        file.write("\n-------------------------------------------------------------------------\n")


user1 = final_settlement()

user1.details(emp_name = "ATHIRA",emp_id = 1234 ,grade = 2,DOJ = "10-04-2020", DOL = "16-12-2025")

user1.payments(leave_taken = 3, nhd = 1, bonus_percent = 10,shift = "N",working_days = 20,exgratia=0)

user1.deductions(asset_value = 0, days_recovery = 2,pfp=4,adv=0,other_ded=0)

user1.final_pay()
