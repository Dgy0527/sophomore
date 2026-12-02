def rabbit(n):
    if n == 1 or n == 2:
        return 1
    else:
        return rabbit(n-1) + rabbit(n-2)

# 一年12个月
res = rabbit(12)
print(f"一年后兔子共有{res}对")