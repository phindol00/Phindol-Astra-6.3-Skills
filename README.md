# PHINDOL Astra 6.3 Skills

핀돌하우스와 핀돌오피스의 3D 제작에 사용하는 커스텀 스킬 모음입니다.

## [PHINDOL Astra 3D](skills/phindol-astra-3d/SKILL.md) · v1.0

- 층별 평면도와 계단 기준점을 맞추고 상단 뷰와 사선 뷰를 대조합니다.
- 캐릭터의 착석과 좌석 예약, 동작 취소, 의상 변형을 점검합니다.
- 모바일 터치와 렌더링 성능을 같은 조건에서 비교합니다.

[사례 5건과 적용 근거](skills/phindol-astra-3d/references/cases.md) · [노드 검사기](skills/phindol-astra-3d/scripts/check_scene.py)

## 사용 예시

스킬을 지원하는 환경에 `skills/phindol-astra-3d` 폴더를 등록한 후 다음처럼 요청하세요.

> 핀돌하우스의 세 층을 계단 기준으로 정렬하고 평면도와 어긋난 부분을 표시해 줘.

## GLB 및 glTF 검사

저장소 루트에서 Python 3으로 실행합니다. 모델 경로와 노드 이름은 실제 파일에 맞게 바꾸세요.

```sh
python3 skills/phindol-astra-3d/scripts/check_scene.py model.glb B1 1F 2F
```

기본 장면에서 지정한 이름이 각각 한 번씩 나오는지 확인합니다. 종료 코드 0은 통과, 1은 누락 또는 중복, 2는 입력 오류입니다. 위치와 리깅은 별도로 확인하세요.
