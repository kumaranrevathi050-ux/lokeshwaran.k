#os module
import os
#get current working directory
print('current directory:',os.getcwd())
#create a folder
folder='loki'
if not os.path.exists(folder):
    os.mkdir(folder)
    print('folder created successfully')
#list files and folders
print('file:',os.path.exists(folder))
#check whether folder exist
print('folder exists:',os.path.exists(folder))
#get operating system name
print('operating system:',os.name)

#sys module
import sys
#python version
print('python:',sys.platform)
#maximum integer size
print('maximum integer:',sys.maxsize)
#python executable location
print('python location:',sys.executable)
#command line arguments
print('arguments:',sys.argv)

#datetime module
import datetime
#current date and time
now=datetime.datetime.now()
print('current date:',now.date())
print('current time:',now.time())
print('current date & time:',now)
#create a specific date
birthday = datetime.date(2004,10,29)
print('birthday:',birthday)
#calculate age in years
today=datetime.date.today()
age=today.year-birthday.year
if(today.month,today.day)<(birthday.month,birthday.day):
    age-=1
print('age:',age)

#calendar module
import calendar
year=2029
month=12
#display complete year
print(calendar.calendar(year))
#display particular month
print(calendar.month(year,month))
#check leap year
print('is leap year:',calendar.isleap(year))
#number of days in a month
print('day:',calendar.monthrange(year,month)[1])


#Time module
import time
print('program started')
#current timestamp
print('timestamp:',time.time())
#current local time
print('local time:',time.ctime())
#delay execution
print('waiting..')
time.sleep(4)
print('Hi i am loki')
#measure execution time
start=time.time()
for i in range(1000000):
    pass
end=time.time()
print('execution time:',end-start)


#Webbrowser module
import webbrowser
#open youtube
webbrowser.open('https://www.youtube.com')


#Winsound module
import winsound
#simple beep sound
winsound.Beep(1500,1000)

'''
#PYwhatkit
#pip install pywhatkit
import pyehatkit
phone='6369607823'
message='Hello!'
#schedule whatapp message
pyehatkit.sendwhatmsg(6369607823,Hello,12,37)
print('whatsapp message  scheduled')
pywhatkit.playonyt('python programming tutorial')
print('you tube video opened')


#pillow(pil)
#pip install pillow
from pil import image,imagedraw
#create a new image
immg=image.new('RGB',(500,300),'lightblue')
draw=imagedraw.draw(img)
draw.text((150,130),'hello python!',fill='black')
img.save('python_image.png')
img.show()
print('image created successfully')
from pil import image
img=image.open('python_image.png')
resized=img.resize((250,150))
resized.save('resized_image.png')
print('image resized successfully')
'''









































