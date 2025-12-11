#Boyer–Moore Voting Algorithm
def majority_elements(nums, k):
    if k < 2:
        raise ValueError("k must be >= 2")

    # Step 1: Candidate selection
    counters = {}

    for x in nums:
        if x in counters:
            counters[x] += 1
        elif len(counters) < k - 1:
            counters[x] = 1
        else:
            # decrease all counters
            to_remove = []
            for c in counters:
                counters[c] -= 1
                if counters[c] == 0:
                    to_remove.append(c)
            for c in to_remove:
                del counters[c]

    # Step 2: Verification
    # Reset counts
    for c in counters:
        counters[c] = 0

    for x in nums:
        if x in counters:
            counters[x] += 1

    # Collect results
    result = []
    threshold = len(nums) // k
    for c, count in counters.items():
        if count > threshold:
            result.append(c)

    return result

arr = [1,1,1,2,2,2,3]
print(majority_elements(arr, 3))



#If the frequency threshold is > n/k,
#then at most k–1 elements can exceed it.
