class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        emailToEmail = defaultdict(list)
        emailToName = {} # email to name of each email, only for the purpose of grabbing names for output
        # [["John","johnsmith@mail.com","john_newyork@mail.com"],["John","johnsmith@mail.com","john00@mail.com"],["Mary","mary@mail.com"],["John","johnnybravo@mail.com"]]
        # johnsmith@mail.com ==> [john_newyork@mail.com]
        # john_newyork@mail.com ==> johnsmith@mail.com
        # 
        for account in accounts:
            name = account[0]
            firstEmail = account[1]
            
            for i in range(1, len(account)):
                email = account[i]
                emailToName[email] = name
                if email not in emailToEmail:
                    emailToEmail[email] = []
                if email != firstEmail:
                    emailToEmail[firstEmail].append(email)
                    emailToEmail[email].append(firstEmail)
                
                
        
        # print(emailToEmail)
        # print("__________")
        # print(emailToName)

        # call bfs/dfs on each unseen email
        res = []
        seen = set()
        for arr in accounts:
            for i in range(1, len(arr)):
                email = arr[i]
                name = emailToName[email]

                if email not in seen:
                    resultArray = [name, email]
                    # bfs
                    seen.add(email)
                    queue = deque()
                    queue.append(email)
                    while queue:
                        entry = queue.popleft()

                        for adjEmail in emailToEmail[entry]:
                            if adjEmail not in seen:
                                seen.add(adjEmail)
                                queue.append(adjEmail)
                                resultArray.append(adjEmail)
                    res.append([name] + sorted(resultArray[1:]))
        return res