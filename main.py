# 프롬프트 카테고리 목록
CATEGORIES = [
    "텍스트 생성",
    "이미지 생성",
    "영상 생성",
    "페르소나",
    "자동화",
    "기타",
]


# 프로그램 시작 시 제공되는 기본 프롬프트
prompts = [
    {
        "title": "충남대 근처 카페 홍보 문구",
        "content": (
            "충남대학교 학생을 대상으로 카페 홍보 문구를 작성해주세요. "
            "조용한 휴식 공간, 친절한 응대, 대표 음료와 "
            "인스타그램 방문 인증 이벤트를 포함해주세요. "
            "과장된 표현은 사용하지 말고 실용적이고 부담 없는 어조로 작성해주세요."
        ),
        "category": "텍스트 생성",
        "favorite": False,
    },
    {
        "title": "대학생 대상 카페 홍보 포스터",
        "content": (
            "충남대학교 근처의 조용한 카페를 홍보하는 세로형 포스터를 생성해주세요. "
            "따뜻하고 편안한 카페 내부와 대표 음료를 보여주고, "
            "대학생이 부담 없이 방문할 수 있는 분위기로 표현해주세요. "
            "전체 디자인은 깔끔하고 실용적인 SNS 광고 스타일로 제작해주세요."
        ),
        "category": "이미지 생성",
        "favorite": False,
    },
    {
        "title": "활기찬 유성구 골목 영상",
        "content": (
            "Create a vertical 9:16 promotional video showing a lively alley "
            "in Yuseong-gu filled with students and local customers. "
            "Use warm lighting, natural character movement, and a smooth "
            "camera motion to create an energetic closing scene."
        ),
        "category": "영상 생성",
        "favorite": False,
    },
]


def show_menu():
    """프로그램의 메인 메뉴를 출력한다."""
    print("\n=== 나만의 프롬프트 관리 ===")
    print("1. 프롬프트 추가")
    print("2. 프롬프트 목록")
    print("3. 카테고리별 조회")
    print("4. 프롬프트 검색")
    print("5. 프롬프트 상세 보기")
    print("6. 즐겨찾기 관리")
    print("7. 즐겨찾기 목록")
    print("0. 종료")


def get_required_input(message):
    """빈 값이 아닌 입력을 받을 때까지 반복한다."""
    while True:
        value = input(message).strip()

        if value:
            return value

        print("입력값은 비워둘 수 없습니다. 다시 입력해주세요.")


def get_available_categories():
    """기본 카테고리와 사용자가 직접 추가한 카테고리를 반환한다."""
    categories = CATEGORIES.copy()

    for prompt in prompts:
        category = prompt["category"]

        if category not in categories:
            categories.append(category)

    return categories


def select_category_for_add():
    """프롬프트 추가에 사용할 카테고리를 선택한다."""
    while True:
        print("\n카테고리 선택:")

        for index, category in enumerate(CATEGORIES, start=1):
            print(f"{index}) {category}")

        direct_input_number = len(CATEGORIES) + 1
        print(f"{direct_input_number}) 직접 입력")

        choice = input("선택: ").strip()

        if not choice.isdigit():
            print("숫자로 된 카테고리 번호를 입력해주세요.")
            continue

        category_number = int(choice)

        if 1 <= category_number <= len(CATEGORIES):
            return CATEGORIES[category_number - 1]

        if category_number == direct_input_number:
            return get_required_input("새 카테고리 이름: ")

        print("잘못된 선택입니다. 카테고리 번호를 다시 입력해주세요.")


def print_prompt_list(prompt_items):
    """전달받은 프롬프트 목록을 번호와 함께 출력한다."""
    for prompt_number, prompt in prompt_items:
        favorite_mark = " ⭐" if prompt["favorite"] else ""

        print(
            f"{prompt_number}. "
            f"[{prompt['category']}] "
            f"{prompt['title']}"
            f"{favorite_mark}"
        )


def add_prompt():
    """새로운 프롬프트를 입력받아 목록에 추가한다."""
    print("\n=== 프롬프트 추가 ===")

    title = get_required_input("제목: ")
    content = get_required_input("내용: ")
    category = select_category_for_add()

    new_prompt = {
        "title": title,
        "content": content,
        "category": category,
        "favorite": False,
    }

    prompts.append(new_prompt)

    print(f"\n'{title}' 프롬프트가 추가되었습니다!")
    print(f"현재 총 {len(prompts)}개의 프롬프트가 있습니다.")


def show_list():
    """저장된 모든 프롬프트를 출력한다."""
    print("\n=== 프롬프트 목록 ===")

    if not prompts:
        print("저장된 프롬프트가 없습니다.")
        return

    numbered_prompts = list(enumerate(prompts, start=1))
    print_prompt_list(numbered_prompts)

    print(f"\n총 {len(prompts)}개의 프롬프트")


def show_by_category():
    """선택한 카테고리에 해당하는 프롬프트만 출력한다."""
    print("\n=== 카테고리별 조회 ===")

    categories = get_available_categories()

    for index, category in enumerate(categories, start=1):
        print(f"{index}) {category}")

    print("0) 메인 메뉴로 돌아가기")

    while True:
        choice = input("선택: ").strip()

        if choice == "0":
            print("메인 메뉴로 돌아갑니다.")
            return

        if not choice.isdigit():
            print("카테고리 번호는 숫자로 입력해주세요.")
            continue

        category_number = int(choice)

        if not 1 <= category_number <= len(categories):
            print("존재하지 않는 카테고리 번호입니다.")
            continue

        selected_category = categories[category_number - 1]

        results = [
            (index, prompt)
            for index, prompt in enumerate(prompts, start=1)
            if prompt["category"] == selected_category
        ]

        print(f"\n[{selected_category}] 카테고리 프롬프트:")

        if not results:
            print("해당 카테고리에 등록된 프롬프트가 없습니다.")
            return

        print_prompt_list(results)
        print(f"\n총 {len(results)}개의 프롬프트")
        return


def search_prompt():
    """제목 또는 내용에 검색어가 포함된 프롬프트를 출력한다."""
    print("\n=== 프롬프트 검색 ===")

    keyword = get_required_input("검색어: ")
    normalized_keyword = keyword.casefold()

    results = [
        (index, prompt)
        for index, prompt in enumerate(prompts, start=1)
        if normalized_keyword in prompt["title"].casefold()
        or normalized_keyword in prompt["content"].casefold()
    ]

    print("\n검색 결과:")

    if not results:
        print(f"'{keyword}' 검색 결과가 없습니다.")
        return

    print_prompt_list(results)
    print(f"\n{len(results)}개의 프롬프트를 찾았습니다.")


def get_prompt_number(message):
    """유효한 프롬프트 번호를 입력받는다."""
    if not prompts:
        print("저장된 프롬프트가 없습니다.")
        return None

    while True:
        value = input(f"{message} (0: 돌아가기): ").strip()

        if value == "0":
            print("메인 메뉴로 돌아갑니다.")
            return None

        if not value.isdigit():
            print("프롬프트 번호는 숫자로 입력해주세요.")
            continue

        prompt_number = int(value)

        if not 1 <= prompt_number <= len(prompts):
            print("존재하지 않는 프롬프트 번호입니다.")
            continue

        return prompt_number


def show_detail():
    """선택한 프롬프트의 전체 정보를 출력한다."""
    print("\n=== 프롬프트 상세 보기 ===")

    if not prompts:
        print("저장된 프롬프트가 없습니다.")
        return

    show_list()
    prompt_number = get_prompt_number("\n번호 입력")

    if prompt_number is None:
        return

    prompt = prompts[prompt_number - 1]
    favorite_mark = "⭐" if prompt["favorite"] else "설정 안 됨"

    print("\n────────────────────────────")
    print(f"제목: {prompt['title']}")
    print(f"카테고리: {prompt['category']}")
    print(f"즐겨찾기: {favorite_mark}")
    print("────────────────────────────")
    print("내용:")
    print(prompt["content"])
    print("────────────────────────────")


def toggle_favorite():
    """선택한 프롬프트의 즐겨찾기 상태를 변경한다."""
    print("\n=== 즐겨찾기 관리 ===")

    if not prompts:
        print("저장된 프롬프트가 없습니다.")
        return

    show_list()
    prompt_number = get_prompt_number("\n프롬프트 번호 입력")

    if prompt_number is None:
        return

    prompt = prompts[prompt_number - 1]
    prompt["favorite"] = not prompt["favorite"]

    if prompt["favorite"]:
        print(f"'{prompt['title']}' 프롬프트를 즐겨찾기에 추가했습니다!")
    else:
        print(f"'{prompt['title']}' 프롬프트를 즐겨찾기에서 해제했습니다!")


def show_favorites():
    """즐겨찾기로 설정된 프롬프트만 출력한다."""
    print("\n=== 즐겨찾기 목록 ===")

    favorite_prompts = [
        (index, prompt)
        for index, prompt in enumerate(prompts, start=1)
        if prompt["favorite"]
    ]

    if not favorite_prompts:
        print("즐겨찾기된 프롬프트가 없습니다.")
        return

    print_prompt_list(favorite_prompts)
    print(f"\n총 {len(favorite_prompts)}개의 즐겨찾기")


def run_program():
    """사용자가 종료할 때까지 메뉴와 기능을 반복해서 실행한다."""
    while True:
        show_menu()
        choice = input("선택: ").strip()

        if choice == "1":
            add_prompt()

        elif choice == "2":
            show_list()

        elif choice == "3":
            show_by_category()

        elif choice == "4":
            search_prompt()

        elif choice == "5":
            show_detail()

        elif choice == "6":
            toggle_favorite()

        elif choice == "7":
            show_favorites()

        elif choice == "0":
            print("프로그램을 종료합니다.")
            break

        else:
            print("잘못된 입력입니다. 메뉴 번호를 다시 입력해주세요.")


if __name__ == "__main__":
    try:
        run_program()
    except (KeyboardInterrupt, EOFError):
        print("\n프로그램을 안전하게 종료합니다.")