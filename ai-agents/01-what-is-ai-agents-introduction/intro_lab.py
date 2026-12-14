"""Choose an approved tool."""

def run_tool(tool, text):
    approved = {'count_words': lambda value: len(value.split())}
    if tool not in approved:
        raise ValueError('Tool is not approved')
    return approved[tool](text)


if __name__ == "__main__":
    print(run_tool('count_words', 'write a report'))
