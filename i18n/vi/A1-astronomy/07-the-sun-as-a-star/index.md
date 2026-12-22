---
title: Mặt Trời, một ngôi sao
source: content/A1-astronomy/07-the-sun-as-a-star/index.md
source_hash: 55d56a5d
translator: agent:m1ch08
reviewed_by: ""
---

::: figure fig:str-opening {fig=a1-07-opening width=1}
Mặt Trời ngày 8 tháng 5 năm 2024 lúc 00:00 UT, do Đài quan sát Động lực học Mặt Trời (SDO) ghi lại [@pesnell2012]. (a) Ảnh trong ánh sáng nhìn thấy của thiết bị HMI [@scherrer2012], đã khử hiện tượng tối dần về phía mép. Nhóm vết đen lớn 13664 nằm phía nam tâm đĩa. (b) Ảnh chụp sáu phút sau ở $\qty{17.1}{nm}$ của thiết bị AIA [@lemen2012], tức ánh sáng của ion sắt trong khí ở khoảng $\qty{6e5}{K}$. Ảnh vẽ dạng âm bản, nên khí sáng nhất lại tối nhất: những vòng khí nóng vươn lên phía trên các nhóm vết đen. Cả hai ảnh được vẽ từ bản sao cỡ nhỏ của ảnh xem trước [@sdo2026]. Ảnh do NASA/SDO và các nhóm khoa học AIA, EVE và HMI cung cấp.
:::

Mỗi giây Mặt Trời phát ra khoảng $\qty{3.8e26}{J}$ dưới dạng ánh sáng, và công suất này gần như không đổi suốt hàng tỉ năm. Ta biết điều đó vì những hạt đá trên Trái Đất còn mang dấu vết của nước lỏng từ 4,4 tỉ năm trước. Thế nhưng một đám lửa to bằng Mặt Trời sẽ cháy hết chỉ trong vài nghìn năm. Vậy Mặt Trời là gì? @fig:str-opening chụp Mặt Trời hai lần trong cùng một ngày, ở hai loại ánh sáng. Trong ánh sáng nhìn thấy, nó là cái đĩa nhẵn với vài vết tối. Trong vùng tử ngoại xa, khí nóng treo thành những vòng ngay phía trên các vết ấy.

Câu hỏi của chương này là: điều gì giữ cho Mặt Trời sáng suốt hàng tỉ năm? Muốn trả lời, ta phải biết mình đang hỏi về cái gì. Vì vậy trước hết ta đo Mặt Trời như một ngôi sao, bằng các công cụ của những chương trước. Công suất có được từ thông lượng ở Chương 4 và đơn vị thiên văn ở Chương 3. Kích thước có được từ góc nhìn, khối lượng từ quỹ đạo Trái Đất, và nhiệt độ từ định luật vật đen. Có những con số này rồi, ta thử ba nguồn năng lượng, và hai trong số đó thất bại.

Ta bắt đầu từ phía trên không khí, nơi @sec:str-solar-constant đo thông lượng ánh sáng Mặt Trời và đổi nó thành độ trưng của Mặt Trời. Sau đó @sec:str-size-mass-temp tìm bán kính, khối lượng, khối lượng riêng trung bình và nhiệt độ bề mặt. Có các số liệu ấy trong tay, @sec:str-energy-source xác định tuổi Trái Đất và hỏi ngọn lửa hóa học hay sự co lại chậm chạp có thể nuôi Mặt Trời bao lâu. Không nguồn nào trụ được, và Eddington đã chỉ sang hướng khác: khối lượng của nguyên tử. Các mục sau đi theo phản ứng nhiệt hạch hiđrô trong lõi, nhìn vào bên trong và lên bề mặt Mặt Trời, rồi làm bài thực hành đo xem Mặt Trời quay nhanh đến đâu.

## Mục tiêu

Sau chương này, bạn có thể:

- tính độ trưng của Mặt Trời từ hằng số mặt trời, và tính bán kính, khối lượng, khối lượng riêng trung bình và nhiệt độ bề mặt từ các phép đo ở những chương trước;
- dựa vào thang thời gian của từng nguồn, chỉ ra rằng cả hóa học lẫn sự co lại chậm đều không nuôi nổi Mặt Trời trong 4,6 tỉ năm;
- đọc tuổi Trái Đất từ chì trong thiên thạch;
- giải thích vì sao việc so khối lượng bốn nguyên tử hiđrô với một nguyên tử heli lại chỉ ra nguồn năng lượng của Mặt Trời;
- giải thích chuỗi proton-proton, phần khối lượng biến thành năng lượng, và thời gian sống của Mặt Trời;
- ước tính áp suất và nhiệt độ ở tâm Mặt Trời, và thời gian ánh sáng cần để thoát ra ngoài;
- đo chuyển động quay của Mặt Trời từ vết đen, và đọc chu kì mười một năm trong bản ghi vết đen.

## Bạn đã sẵn sàng chưa?

Chương này dùng thông lượng và độ trưng, đơn vị thiên văn và định luật thứ ba của Kepler có tính đến khối lượng. Chương cũng dùng định luật Stefan-Boltzmann, thế năng hấp dẫn và năng lượng nghỉ $E = mc^2$. Hãy thử trả lời các câu hỏi. Nếu sai câu nào, hãy đọc lại phần được ghi sau câu đó.

::: check chk:str-ready
1. Một bóng đèn phát ra $\qty{100}{W}$ ánh sáng đều về mọi hướng. Tìm thông lượng ở cách đèn $\qty{2.0}{m}$. (@eq:tel-inverse-square)
2. Một đơn vị thiên văn dài bao nhiêu mét, và ánh sáng đi hết quãng đó mất bao lâu? (@sec:kep-au)
3. Một vệ tinh đi quanh hành tinh trên đường tròn bán kính $a$ với chu kì $T$. Viết khối lượng hành tinh theo $a$, $T$ và $G$. (@eq:kep-mass)
4. Vật đen ở $\qty{300}{K}$ phát ra $\qty{459}{W/m^2}$. Ở $\qty{600}{K}$ nó phát ra bao nhiêu? (@eq:bbr-stefan)
5. Viết thế năng hấp dẫn của khối lượng $m$ ở khoảng cách $r$ tính từ tâm quả cầu khối lượng $M$. Vì sao thế năng này âm? (@eq:gravitational-potential-energy)
6. Theo $E = mc^2$, $\qty{1}{g}$ khối lượng ứng với bao nhiêu năng lượng? (@eq:fst-rest-energy)
:::

## Dự đoán

Trước khi đo đạc, hãy thử đoán. @fig:str-predict cho thấy ba cách thắp sáng một mặt trời. Cách thứ nhất là ngọn lửa, trong đó than cháy trong ôxi. Cách thứ hai là khối khí co lại chậm, khiến khí rơi vào trong và nóng lên. Ở cách thứ ba, có điều gì đó xảy ra với chính các nguyên tử.

::: figure fig:str-predict {fig=a1-07-predict width=0.8}
Ba cách thắp sáng một mặt trời, vẽ dạng hoạt hình. Trái: khối than và ôxi đang cháy. Giữa: khối khí đang co lại, với các mũi tên hướng vào trong. Phải: bốn hạt nhân nhỏ kết hợp thành một. Mỗi mặt trời có khối lượng bằng Mặt Trời của chúng ta và phát ra cùng công suất.
:::

Trước khi đọc tiếp, hãy ghi lại các phỏng đoán của bạn. Cho Mặt Trời khối lượng $\qty{2e30}{kg}$ và công suất như hiện nay. Mỗi cách trong ba cách có thể giữ cho nó sáng bao lâu: một nghìn năm, một triệu năm, hay mười tỉ năm? Cách nào có thể giữ ấm Trái Đất trong suốt thời gian sự sống phát triển? @sec:str-energy-source trả lời cho hai cách đầu, các mục sau trả lời cho cách thứ ba.
