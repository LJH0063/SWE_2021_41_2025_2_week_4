def isHappy(n):
  number_list = []
  current_number = n
  new_number = 0

  while (True):
    while (current_number >= 1):
      new_number += (current_number % 10) ** 2
      current_number = current_number // 10
    #print(new_number)

    if (new_number == 1):
      return True

    if (new_number in number_list):
      return False

    number_list.append(new_number)
    current_number = new_number
    new_number = 0

if __name__ == "__main__":
    sample0_output = isHappy(19)
    sample1_output = isHappy(2)
    
    with open("/app/bind_mount/output.txt", "w") as f:
        f.write(f"19: {sample0_output}\n")
        f.write(f"2: {sample1_output}\n")
        
    print("Results saved to /app/bind_mount/output.txt")