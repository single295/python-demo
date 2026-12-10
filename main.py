import utils

def main():
	print("hello world")
	name=input("name:")
	if not name.strip():
		name="student"

	greeting = utils.get_greeting(name)
	print(greeting)
	print("success")

if __name__=="__main__":
	#main()
