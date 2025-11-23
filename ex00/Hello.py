ft_list = ["Hello", "tata!"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello" : "titi!"}

#list
ft_list[1] = "world"

#tuple
tmp_lsit = list(ft_tuple)
tmp_lsit[1] = "Morocco"
ft_tuple = tuple(tmp_lsit)

# set
ft_set.remove("tutu!")
ft_set.add("Benguerir")

# dict
ft_dict["Hello"] = "1337 Benguerir"

print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)