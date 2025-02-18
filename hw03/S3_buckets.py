import boto3

def main_menu():
    print('The S3 Bucket Menu')
    print('Enter 1 to list the buckets')
    print('Enter 2 for backup files')
    print('Enter 3 to list all the objects in the S3 bucket')
    print('Enter 4 to download a specific object ')
    print('Enter 5 to exit')
    
    while True:
        option = input('Enter your option number: ')
        if option.isdigit():
            option = int(option)

            if option == 1:
                list_buckets()
            elif option == 2:
                pass
            elif option == 3:
                pass
            elif option == 4:
                pass
            elif option == 5:
                break
            else:
                print('invalid option')
        else:
            print('invalid option, try again')


def list_buckets():
    s3 = boto3.client('s3')
    response = s3.list_buckets()
    for bucket in response['Buckets']:
        print(f' {bucket["Name"]}')

main_menu()
