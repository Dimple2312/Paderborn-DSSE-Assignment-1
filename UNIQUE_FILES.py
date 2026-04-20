from pydriller import Repository

REPO_URL = "https://github.com/apache/jclouds"

ISSUE_IDS = ['JCLOUDS-27','JCLOUDS-43','JCLOUDS-276','JCLOUDS-435','JCLOUDS-1548']

matched_commit_hashes = set()
unique_file_paths = set()
total_loc_changed = 0

print(f"Analyzing {REPO_URL}...\n")


for commit in Repository(REPO_URL).traverse_commits():

    if any(issue_id in commit.msg for issue_id in ISSUE_IDS):
        
        matched_commit_hashes.add(commit.hash)
        total_loc_changed += commit.lines
        
        for m_file in commit.modified_files:
           
            path = m_file.new_path or m_file.old_path
            if path:
                unique_file_paths.add(path)

num_commits = len(matched_commit_hashes)
num_unique_files = len(unique_file_paths)

if num_commits > 0:
    avg_unique_files = num_unique_files / num_commits
    avg_loc_per_commit = total_loc_changed / num_commits

    print(f"RESULTS FOR: {', '.join(ISSUE_IDS)}")
   
    print(f"Total Matched Commits:     {num_commits}")
    print(f"Total Unique Files:        {num_unique_files}")
    print(f"Total LOC Changed:         {total_loc_changed}")
   
    print(f"Avg Unique Files/Commit:   {avg_unique_files:.2f}")
    print(f"Avg LOC Change/Commit:     {avg_loc_per_commit:.2f}")
   
else:
    print(f"No commits found matching IDs: {ISSUE_IDS}")
