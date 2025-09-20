
def truck(weights , k):
        l = max(weights)
        h = sum(weights)
        ans = h
        while(l<=h):
            mid = l + (h-l)//2
            s , k0 = 0 , 1
            for i in weights:
                if(s+i>mid):
                    s = i
                    k0+=1
                else:
                    s+=i
            if(k0<=k):
                ans = min(ans , mid)
                h = mid -1
            else:
                l = mid + 1
        return ans
print(truck([10,1,1,1],2))