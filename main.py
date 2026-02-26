from twilio.rest import Client
from datetime import datetime, timedelta
import time
account_sid ='AC62e0dda7e2354596119975c554d09a83'
auth_token ='b4024f818fa8f11b64c50af4ab851c6a'

client = Client(account_sid, auth_token)

def send_watsapp_message(recipient_number,messege_body):
    try:
        message = client.messages.create(
            from_ = 'whatsapp:+14155238886',
            body=message_body,
            to=f'whatsapp:{recipient_number}'
        )
        print(f'message sent successfully! message sid{message.sid}')
    except Exception as e:
        print('an error occurred')

name = input("enter the recipient name = ")
recipient_number = input("enter the recipient whatsapp number with contry code (e.g, +12345):")
message_body = input(F'enter the messege you want to send to {name}: ')

date_str = input('enter the date to send the message (YYYY-MM-DD): ')
time_str = input('enter the time to send the message (HH:MM in 24hourn format): ')

# Corrected Code:
schedule_datetime = datetime.strptime(f'{date_str} {time_str}', "%Y-%m-%d %H:%M")
current_datetime = datetime.now()

time_difference = schedule_datetime - current_datetime
delay_seconds = time_difference.total_seconds()

if delay_seconds <= 0:
    print('the specified time is in the past. please enter a future date and time: ')
else:
    print(f'message scheduled to be sent to {name} at {schedule_datetime}.')

    time.sleep(delay_seconds)

    send_watsapp_message(recipient_number, message_body)

