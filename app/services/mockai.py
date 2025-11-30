
#  PYTHON
# -----------------------------
def suggest_python(code: str):
    rules = {
        
        "list": "[1, 2, 3, 4]",
        "[]": "[1, 2, 3]",
        "arr": "[10, 20, 30]",
        "array": "[5, 6, 7, 8]",

       
        "print": "print('Hello World')",
        "for": "for i in range(10):\n    print(i)",
        "if": "if condition:\n    print('True')",
        "while": "while True:\n    print('Loop')",
        "def": "def my_function():\n    pass",
    }

    for key, suggestion in rules.items():
        if key in code:
            return suggestion
    return "[1, 2, 3]"
    


#  JAVASCRIPT
# -----------------------------
def suggest_js(code: str):
    rules = {
       
        "[]": "[1, 2, 3]",
        "array": "const arr = [10, 20, 30];",
        "new Array": "const arr = new Array(5);",
        "arr": "const arr = [1, 2, 3, 4];",

      
        "console": "console.log('Hello World');",
        "for": "for (let i = 0; i < 10; i++) {\n  console.log(i);\n}",
        "if": "if (condition) {\n  console.log('True');\n}",
        "function": "function myFunction() {\n  return;\n}",
        "while": "while(true) {\n  console.log('loop');\n}"
    }

    for key, suggestion in rules.items():
        if key in code:
            return suggestion
    return "const arr = [1, 2, 3];"



#  C++
# -----------------------------
def suggest_cpp(code: str):
    rules = {
        
        "[]": "int arr[5] = {1, 2, 3, 4, 5};",
        "array": "int arr[3] = {10, 20, 30};",
        "vector": "std::vector<int> arr = {1, 2, 3};",
        "arr": "int arr[4] = {5, 6, 7, 8};",

        
        "cout": 'std::cout << "Hello World";',
        "for": "for (int i = 0; i < 10; i++) {\n    std::cout << i << std::endl;\n}",
        "if": "if (condition) {\n    std::cout << \"True\";\n}",
        "while": "while(true) {\n    std::cout << \"Loop\";\n}",
        "int": "int main() {\n    return 0;\n}"
    }

    for key, suggestion in rules.items():
        if key in code:
            return suggestion
    return "int arr[3] = {1, 2, 3};"


# -----------------------------
#  JAVA
# -----------------------------
def suggest_java(code: str):
    rules = {
        
        "[]": "int[] arr = {1, 2, 3};",
        "array": "int[] arr = new int[]{10, 20, 30};",
        "ArrayList": "ArrayList<Integer> list = new ArrayList<>();",
        "arr": "int[] arr = new int[]{5, 6, 7, 8};",

        
        "System": 'System.out.println("Hello World");',
        "for": "for(int i = 0; i < 10; i++) {\n    System.out.println(i);\n}",
        "if": "if(condition) {\n    System.out.println(\"True\");\n}",
        "while": "while(true) {\n    System.out.println(\"Loop\");\n}",
        "class": "public class Main {\n    public static void main(String[] args) {\n    }\n}"
    }

    for key, suggestion in rules.items():
        if key in code:
            return suggestion
    return "int[] arr = {1, 2, 3};"



def get_suggestion(language: str, code: str):
    language = language.lower()

    if language in ["py", "python"]:
        return suggest_python(code)

    if language in ["js", "javascript"]:
        return suggest_js(code)

    if language == "cpp":
        return suggest_cpp(code)

    if language == "java":
        return suggest_java(code)


    return "print('Hello World')"
