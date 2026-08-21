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


def run_program():
    """메뉴를 반복해서 보여주고 사용자의 선택을 처리한다."""
    while True:
        show_menu()
        choice = input("선택: ").strip()

        if choice == "0":
            print("프로그램을 종료합니다.")
            break

        elif choice in {"1", "2", "3", "4", "5", "6", "7"}:
            print("선택한 기능은 현재 개발 중입니다.")

        else:
            print("잘못된 입력입니다. 메뉴 번호를 다시 입력해주세요.")


if __name__ == "__main__":
    run_program()