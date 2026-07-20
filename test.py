from twilio.rest import Client

account_sid = 'ACfc8c228211dd5c9c97b8663b489f698b'
auth_token = '2d3f69f12d0d8a7b21a240f2db9c9fc8'
client = Client(account_sid, auth_token)

message = client.messages.create(
  from_='whatsapp:+14155238886',
  content_sid='HXb5b62575e6e4ff6129ad7c8efe1f983e',
  content_variables='{"1":"12/1","2":"3pm"}',
  to='whatsapp:+917249627240'
)

print(message.sid)