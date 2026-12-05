CS4288 Project 5 Readme
sangam.subedi@vanderbilt.edu

Generative AI Disclosure

For each item, mark with [x] if you used generative AI for that
category.  Then, describe how you used it in one paragraph.

[x] Conceptual understanding.

    I used an LLM to explain the information-retrieval and systems concepts
    behind the project: TF-IDF term weighting, inverse document frequency,
    document normalization factors, cosine similarity, PageRank, the MapReduce
    shuffle/sort/group model, stopword filtering vs. IDF down-weighting, and
    index sharding. I asked it to walk through why the inverted-index pipeline
    needs multiple passes and how the query score combines TF-IDF with
    PageRank via the weight parameter.

[x] High-level design.

    I used an LLM to plan the architecture: the package/directory layout for
    the pipeline, Index Server, and Search Server; how to decompose the
    pipeline into MapReduce jobs (document count, term frequency, IDF,
    normalization factor, and a final assemble-and-segment job); and which
    functions each module should contain. We discussed design trade-offs, such
    as computing term frequency directly in the parsing job instead of adding a
    separate pass, and how to satisfy the custom partitioner while keeping
    per-term lines sorted by document id.

[x] Implementation.

    I used an LLM to help write the map/reduce programs (map0-map4,
    reduce0-reduce4, partition.py) and pipeline.sh, the Index Server Flask app
    and its scoring logic, the Search Server views/templates/model with
    threaded fan-out and result merging, and the bin/ scripts (install, index,
    search, searchdb).

[ ] Test cases.

    I did not use an LLM to write test cases. The public tests were provided
    with the starter files.

[x] Testing.

    I used an LLM to run the provided pytest suite, interpret failures, verify
    outputs against the example data, and iterate on the code and style
    (pylint, pycodestyle, pydocstyle) until the tests passed.

[x] End-to-end use.

    I provided the assignment spec to the LLM and worked through the project
    with it across all phases, while making the design decisions myself and
    directing the build one step at a time.


We may allot up to 3% bonus credit to students who provide their entire
chat history/transcripts.



If you did not use any generative AI for this assignment, please mark
below:

[ ] On my honor as a student, I have not used generative AI or LLMs in
any way to complete any part of this assignment.
