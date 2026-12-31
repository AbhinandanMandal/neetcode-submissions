class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        # Making dictionary using names and heights
        people_hash = dict(zip(heights, names))
        # sorting the names and heights
        sorted_people = dict(sorted(people_hash.items(), key = lambda item: item[0], reverse=True))
        return list(sorted_people.values())
        


        