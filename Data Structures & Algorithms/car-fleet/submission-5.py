class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # sort based on position first?
        # then, we need to go in order of earliest car
        # maybe it's: if an earlier car reaches target
        # at an earlier time than a future car, that means
        # they combine
        # so calculate time to reach target for each car
        # and see how many overlaps occur?
        
        # once we get a car with a later arrival than the stack
        # head, we need to pop until the head either doesnt exist
        # or until the head arrives later
        # we need to have increasingly quicker arrivals

        combined = sorted(zip(position, speed))
        position, speed = zip(*combined)

        n = len(position)
        times = []
        for i in range(n):
            time = (target-position[i])/speed[i]
            #print(time)
            while times and time >= times[-1]:
                # condense all the preceding ones
                # that arrive sooner than the current
                times.pop()
            times.append(time)
        return len(times)
                