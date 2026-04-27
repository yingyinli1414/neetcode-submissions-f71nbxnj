import heapq
class Solution:
    def dfs(self, src, cumWeigt, edgesMap, result):
        #print(edgesMap,src)
        edges=edgesMap[src]
        if len(edges)==0:
            return result
        for e in edges:
            connectedV=e[1]
            weight=e[0]
            if result[connectedV]==-1:
                result[connectedV]=weight+cumWeigt
                result=self.dfs(connectedV,cumWeigt+weight,edgesMap,result)
            elif result[connectedV]!=-1:
                if cumWeigt+weight<result[connectedV]:
                    result[connectedV]=cumWeigt+weight
                    result=self.dfs(connectedV,cumWeigt+weight,edgesMap,result)
        return result        
            

    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        result={}
        edgesMap={}
        for i in range(n):
            if i==src:
                result[i]=0
            else:
                result[i]=-1
            edgesMap[i]=[] 
        for e in edges:
            v1=e[0]
            v2=e[1]
            w=e[2]
            heapq.heappush(edgesMap[v1],(w,v2))
        #print(src, result[src],edgesMap,result)
        result=self.dfs(src,result[src],edgesMap,result)

        return result