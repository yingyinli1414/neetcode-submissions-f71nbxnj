# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        result=[]
        for i in range(len(pairs)):
            currentKey=pairs[i].key
            currentVal=pairs[i].value
            insertIndex=0
            while insertIndex<len(pairs):
                compareKey=pairs[insertIndex].key
                compareVal=pairs[insertIndex].value
                if currentKey<compareKey:
                    break
                if currentKey==compareKey and compareVal==currentVal:
                    break
                
                insertIndex+=1
            if insertIndex !=i:
                left=pairs[0:i]
                right=pairs[i+1:len(pairs)]
                temp=left+right
                temp_left=temp[0:insertIndex]
                temp_right=temp[insertIndex:len(temp)]
                pairs=temp_left+[pairs[i]]+temp_right
            result.append(pairs)
        return result

        ck=5
        id=0
        cmpk=5
