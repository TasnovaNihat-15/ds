

import threading
import time

TEXT = """
distributed systems are fun
map reduce is a programming model
dryad generalizes map reduce into a dag
fun fun fun distributed computing
"""

def vertex_read(_inputs):
    print("[VERTEX read] reading text")
    return TEXT.strip().split("\n")


def vertex_split(inputs):
    print("[VERTEX split] splitting lines into words")
    lines = inputs["read"]
    words = []

    for line in lines:
        words.extend(line.split())

    return words


def run_dag(dag):
    results = {}
    lock = threading.Lock()
    threads = {}

    def worker(name, node):
        for dep in node["deps"]:
            threads[dep].join()

        with lock:
            inputs = {
                dep: results[dep]
                for dep in node["deps"]
            }

        start = time.time()
        output = node["fn"](inputs)

        with lock:
            results[name] = output

        print(f"[JOB MANAGER] {name} completed")

    for name, node in dag.items():
        threads[name] = threading.Thread(
            target=worker,
            args=(name, node)
        )

    for thread in threads.values():
        thread.start()

    for thread in threads.values():
        thread.join()

    return results


## Count the total number of words

def vertex_total_words(inputs):
    words = inputs["split"]
    return len(words)

"total_words": {
    "deps": ["split"],
    "fn": vertex_total_words
}
#Main:
print("Total words:", results["total_words"])

##Calculate the length of each word

def vertex_word_lengths(inputs):
    words = inputs["split"]
    return [(word, len(word)) for word in words]

for word, length in results["word_lengths"]:
    print(word, ":", length)


##Find the longest word

def vertex_longest_word(inputs):
    words = inputs["split"]
    return max(words, key=len)

print("Longest word:", results["longest_word"])

##Find the shortest word

def vertex_shortest_word(inputs):
    words = inputs["split"]
    return min(words, key=len)


print("Shortest word:", results["shortest_word"])


##Count total characters/letters

def vertex_total_letters(inputs):
    words = inputs["split"]
    return sum(len(word) for word in words)


print("Total letters:", results["total_letters"])


##Find words containing more than 5 letters

def vertex_long_words(inputs):
    words = inputs["split"]

    return [
        word for word in words
        if len(word) > 5
    ]

print("Words longer than 5 letters:")

for word in results["long_words"]:
    print(word)



######new
def vertex_group(inputs):
    words = inputs["split"]
    groups = {}

    for w in words:
        groups.setdefault(w, []).append(w)

    return groups


def vertex_count(inputs):
    groups = inputs["group"]

    return {
        word: len(bucket)
        for word, bucket in groups.items()
    }

##Find the most frequently occurring word

def vertex_most_frequent(inputs):
    counts = inputs["count"]

    return max(counts, key=counts.get)

"most_frequent": {
    "deps": ["count"],
    "fn": vertex_most_frequent
}

print("Most frequent word:", results["most_frequent"])

##Display only words that occur more than once

def vertex_repeated_words(inputs):
    counts = inputs["count"]

    return {
        word: count
        for word, count in counts.items()
        if count > 1
    }

print("Repeated words:")

for word, count in results["repeated_words"].items():
    print(word, ":", count)


  ##Display only unique words
    
def vertex_unique_words(inputs):
    words = inputs["split"]

    return sorted(set(words))

"unique_words": {
    "deps": ["split"],
    "fn": vertex_unique_words
}

print("Unique words:")

for word in results["unique_words"]:
    print(word)


##Display the top 3 most frequent words

def vertex_top_three(inputs):
    counts = inputs["count"]

    return sorted(
        counts.items(),
        key=lambda item: item[1],
        reverse=True
    )[:3]
"top_three": {
    "deps": ["count"],
    "fn": vertex_top_three
}

print("Top 3 frequent words:")

for word, count in results["top_three"]:
    print(word, ":", count)