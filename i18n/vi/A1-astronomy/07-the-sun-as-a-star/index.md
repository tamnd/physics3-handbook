---
title: Mặt Trời, một ngôi sao
source: content/A1-astronomy/07-the-sun-as-a-star/index.md
source_hash: "c75f4bf2"
translator: agent:m1ch08
reviewed_by: ""
---

::: figure fig:str-opening {fig=a1-07-opening width=1}
Mặt Trời ngày 8 tháng 5 năm 2024 lúc 00:00 UT, do Đài quan sát Động lực học Mặt Trời (SDO) chụp [@pesnell2012]. (a) Trong ánh sáng khả kiến, do thiết bị HMI chụp [@scherrer2012], đã loại bỏ hiện tượng tối dần về phía mép. Nhóm vết lớn 13664 nằm ở phía nam tâm đĩa. (b) Sáu phút sau, ở $\qty{17.1}{nm}$, do thiết bị AIA chụp [@lemen2012], là ánh sáng của các ion sắt trong khí ở gần $\qty{6e5}{K}$. Ảnh được vẽ dạng âm bản, nên khí sáng nhất có màu tối nhất: những vòng khí nóng đứng phía trên các nhóm vết. Cả hai ảnh được vẽ từ các bản sao nhỏ của ảnh xem trước [@sdo2026]. Ảnh do NASA/SDO và các nhóm khoa học AIA, EVE và HMI cung cấp.
:::

Mỗi giây Mặt Trời phát ra khoảng $\qty{3.8e26}{J}$ dưới dạng ánh sáng. Công suất của nó gần như không đổi trong hàng tỉ năm: những hạt đá trên Trái Đất mang dấu vết của nước lỏng từ 4,4 tỉ năm trước. Một đám lửa to bằng Mặt Trời sẽ cháy hết trong vài nghìn năm. @fig:str-opening cho thấy Mặt Trời hai lần, trong cùng một ngày, trong hai loại ánh sáng. Trong ánh sáng khả kiến nó là một đĩa mịn với vài vết tối. Trong vùng tử ngoại xa nó cho thấy khí nóng bị giữ trong những vòng phía trên các vết.

Câu hỏi của chương này là: điều gì giữ cho Mặt Trời chiếu sáng trong hàng tỉ năm? Để trả lời, trước hết ta đo Mặt Trời như một ngôi sao, bằng các công cụ của những chương trước. Công suất của nó đến từ thông lượng của Chương 4 và đơn vị thiên văn của Chương 3, kích thước từ góc nhìn của nó, khối lượng từ quỹ đạo của Trái Đất, và nhiệt độ từ định luật của vật đen. Sau đó ta thử ba nguồn năng lượng, và hai trong số đó thất bại.

@sec:str-solar-constant đo thông lượng ánh sáng Mặt Trời phía trên không khí và biến nó thành độ trưng của Mặt Trời. @sec:str-size-mass-temp tìm bán kính, khối lượng, khối lượng riêng trung bình và nhiệt độ bề mặt. @sec:str-energy-source xác định tuổi của Trái Đất và hỏi một đám lửa hóa học hay một sự co lại chậm có thể nuôi Mặt Trời trong bao lâu, và Eddington đã chỉ ra khối lượng của các nguyên tử như thế nào. Các mục sau theo dõi phản ứng nhiệt hạch hiđrô trong lõi, nhìn vào bên trong Mặt Trời và bề mặt của nó, và đo trong một bài thực hành xem Mặt Trời quay nhanh đến đâu.

## Mục tiêu

Sau chương này, bạn có thể:

- tính độ trưng của Mặt Trời từ hằng số mặt trời, và bán kính, khối lượng, khối lượng riêng trung bình và nhiệt độ bề mặt của nó từ các phép đo của những chương trước;
- chỉ ra, từ thang thời gian của mỗi nguồn, rằng cả hóa học lẫn một sự co lại chậm đều không thể nuôi Mặt Trời trong 4,6 tỉ năm;
- đọc tuổi của Trái Đất từ chì trong các thiên thạch;
- giải thích vì sao khối lượng của bốn nguyên tử hiđrô so với một nguyên tử heli chỉ ra nguồn năng lượng của Mặt Trời;
- giải thích chuỗi proton-proton, phần khối lượng biến thành năng lượng, và thời gian sống của Mặt Trời;
- ước tính áp suất và nhiệt độ ở tâm Mặt Trời, và thời gian ánh sáng cần để thoát ra khỏi nó;
- đo chuyển động quay của Mặt Trời từ các vết đen, và đọc chu kì mười một năm trong bản ghi các vết đen.

## Bạn đã sẵn sàng chưa?

Chương này dùng thông lượng và độ trưng, đơn vị thiên văn, định luật thứ ba của Kepler có chứa khối lượng, định luật Stefan-Boltzmann, thế năng hấp dẫn và năng lượng nghỉ $E = mc^2$. Hãy thử làm các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được nêu sau câu hỏi đó.

::: check chk:str-ready
1. Một bóng đèn phát ra $\qty{100}{W}$ ánh sáng đều theo mọi hướng. Tìm thông lượng ở cách nó $\qty{2.0}{m}$. (@eq:tel-inverse-square)
2. Một đơn vị thiên văn dài bao nhiêu mét, và ánh sáng cần bao lâu để đi hết nó? (@sec:kep-au)
3. Một vệ tinh đi quanh một hành tinh trên một đường tròn bán kính $a$ trong thời gian $T$. Viết khối lượng của hành tinh theo $a$, $T$ và $G$. (@eq:kep-mass)
4. Một vật đen ở $\qty{300}{K}$ phát ra $\qty{459}{W/m^2}$. Ở $\qty{600}{K}$ nó phát ra bao nhiêu? (@eq:bbr-stefan)
5. Viết thế năng hấp dẫn của một khối lượng $m$ ở khoảng cách $r$ tính từ tâm của một quả cầu khối lượng $M$. Vì sao nó âm? (@eq:gravitational-potential-energy)
6. Theo $E = mc^2$, $\qty{1}{g}$ khối lượng ứng với bao nhiêu năng lượng? (@eq:fst-rest-energy)
:::

## Dự đoán

@fig:str-predict cho thấy ba cách thắp sáng một mặt trời. Trong cách thứ nhất nó là một đám lửa: than cháy trong ôxi. Trong cách thứ hai nó là một khối khí co lại chậm, khí rơi vào trong và nóng lên. Trong cách thứ ba, có điều gì đó xảy ra với chính các nguyên tử.

::: figure fig:str-predict {fig=a1-07-predict width=0.8}
Ba cách thắp sáng một mặt trời, vẽ dạng hoạt hình. Trái: một khối than và ôxi đang cháy. Giữa: một khối khí co lại, với các mũi tên chỉ vào trong. Phải: bốn hạt nhân nhỏ kết hợp thành một. Mỗi mặt trời có khối lượng bằng Mặt Trời của chúng ta và phát ra công suất của nó.
:::

Trước khi đọc tiếp, hãy viết ra các phỏng đoán của bạn. Cho Mặt Trời khối lượng $\qty{2e30}{kg}$ và công suất ngày nay. Mỗi cách trong ba cách có thể giữ cho nó chiếu sáng trong bao lâu: một nghìn năm, một triệu năm, hay mười tỉ năm? Cách nào trong ba cách có thể giữ ấm Trái Đất trong khi sự sống phát triển trên đó? @sec:str-energy-source trả lời cho hai cách đầu, và các mục sau trả lời cho cách thứ ba.
