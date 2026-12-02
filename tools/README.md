# 아침조회 도구
- tools/render.py CARDS_JSON OUT_DIR : 카드 이미지(02.jpg~) 생성. 01.jpg는 memo_cover.py 결과로 덮어씀.
- tools/memo_cover.py COVER_JSON OUT_JPG : 메모지 표지.
  COVER_JSON 예: {"date_line":"12월 2일 아침조회","title":"수출 두 배","sub":"1년 만에 역대 최대","circle":"1,216억 달러","note":"어제 뉴스 12개, 출석 완료!","teaser":["코스피 5,284","민주 31.8%","수능 정답 확정","젠슨 황 청문회"],"char":"bordercollie1","char_h":640}
- 두 스크립트는 /home/claude/cards 경로를 가정함: chars/ (assets/chars 복사), fonts/node_modules/@fontsource/gaegu (npm i @fontsource/gaegu)
- 캐릭터: bordercollie=경제쌤, fox=정치쌤, husky=법과사회쌤, squirrel=사회와문화쌤 (1·2는 옷 버전)
