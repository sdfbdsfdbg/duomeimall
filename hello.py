from redis import Redis


redis_cli=Redis(host='localhost', port=6379, db=0)

redis_cli.set('hello','world')

name=redis_cli.get('hello')
print(name)

redis_cli.delete('hello')
name=redis_cli.get('hello')
x=1
print(name)