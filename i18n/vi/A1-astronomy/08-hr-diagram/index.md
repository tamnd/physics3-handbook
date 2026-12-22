---
title: Biểu đồ Hertzsprung-Russell
source: content/A1-astronomy/08-hr-diagram/index.md
source_hash: "c245b83d"
translator: agent:m1ch12
reviewed_by: ""
---

::: figure fig:hrd-gaia-100pc {fig=a1-08-opening width=1}
Các sao trong vòng $\qty{100}{pc}$ quanh Mặt Trời, theo Gaia DR3 [@vallenari2023] trong bộ dữ liệu `gaia-dr3-100pc`. Cấp sao tuyệt đối $M_G$ chạy dọc trang, theo chỉ số màu $G_\mathrm{BP} - G_\mathrm{RP}$. Hình gồm 227 629 sao có thị sai lớn hơn 10 lần sai số của nó và qua được các bộ lọc của Babusiaux và cộng sự [@babusiaux2018]. Ô càng tối thì càng chứa nhiều sao, từ 1 đến 100 sao trở lên. Các nhãn đánh dấu dãy chính, các sao khổng lồ và các sao lùn trắng. Mặt Trời không có trong dữ liệu; nó được vẽ tại các giá trị của một sao G2 V [@pecaut2013]. Không có hiệu chỉnh cho bụi.
:::

@fig:hrd-gaia-100pc chứa gần một phần tư triệu ngôi sao, tất cả đều trong vòng $\qty{100}{pc}$ quanh Mặt Trời. Mỗi ngôi sao cho một điểm: chỉ số màu của nó theo chiều ngang và độ trưng của nó theo chiều dọc. Các điểm không lấp đầy đồ thị. Phần lớn dồn vào một dải. Một đám mỏng lơ lửng phía trên dải ấy ở bên phải, và một dải mảnh thứ hai nằm xa bên dưới ở bên trái. Mặt Trời nằm giữa dải lớn. Ở những chỗ khác có ít sao.

Vì sao các ngôi sao, sáng tối khác nhau đến thế, lại theo một khuôn mẫu như vậy? Một ngôi sao là một quả cầu khí nóng, và chỉ vài con số mô tả nó: độ trưng, nhiệt độ, bán kính và khối lượng. Biểu đồ cho thấy các con số ấy không tự do. Chương này học cách đọc biểu đồ. Nó tìm kích thước của một ngôi sao từ vị trí của sao trên biểu đồ, rồi sau đó là khối lượng và tuổi.

Ta bắt đầu với nhiệt độ. @sec:hrd-colour-temperature đo nhiệt độ từ màu của một ngôi sao, và đổi một cấp sao thành độ trưng trên mọi bước sóng. @sec:hrd-spectral-classes xếp các sao theo vạch phổ vào các loại O đến M, và giải thích thứ tự ấy bằng vật lí nguyên tử. @sec:hrd-the-diagram vẽ độ trưng theo nhiệt độ, đặt tên các nhóm trên biểu đồ và tìm bán kính của các sao. Các mục sau cân các sao trong hệ đôi, và đọc tuổi của các cụm sao từ biểu đồ.

## Mục tiêu

Sau chương này, em có thể:

- tìm nhiệt độ của một ngôi sao từ chỉ số màu, và độ trưng của nó từ cấp sao tuyệt đối và hiệu chỉnh toàn phần;
- xếp các sao vào các loại quang phổ O, B, A, F, G, K và M, và giải thích vì sao các vạch đổi từ loại này sang loại khác;
- đọc lớp độ trưng của một ngôi sao, và phân biệt một sao khổng lồ với một sao lùn cùng loại quang phổ;
- vẽ biểu đồ HR của các sao trong vòng 100 pc từ Gaia DR3, và gọi tên dãy chính, các sao khổng lồ và các sao lùn trắng;
- tìm bán kính của một ngôi sao từ độ trưng và nhiệt độ, và vẽ các đường bán kính không đổi trên biểu đồ;
- cân các sao trong hệ đôi, hệ đôi thị giác, hệ đôi quang phổ và hệ đôi che khuất, bằng định luật thứ ba của Kepler;
- tìm hệ thức khối lượng - độ trưng từ các hệ đôi che khuất, và từ đó tính thời gian sống của một ngôi sao có khối lượng bất kì;
- đọc tuổi của một cụm sao từ điểm rẽ khỏi dãy chính của nó.

## Em đã sẵn sàng chưa?

Chương này dùng cấp sao và cấp sao tuyệt đối, môđun khoảng cách, và các định luật của Wien và của Stefan và Boltzmann. Nó cũng dùng các mức năng lượng của nguyên tử hiđrô và độ trưng của một quả cầu. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại chỗ được ghi sau câu hỏi.

::: check chk:hrd-ready
1. Sao P có cấp sao 2,0 và sao Q có cấp sao 7,0 trong cùng một dải. Sao nào sáng hơn, và sáng hơn bao nhiêu lần? (@eq:tel-flux-ratio)
2. Một ngôi sao có $m_V = 5{,}0$ và ở cách $\qty{100}{pc}$. Tìm cấp sao tuyệt đối $M_V$ của nó, không có bụi. (@eq:dst-distance-modulus)
3. Một vật đen ở $\qty{6000}{K}$ phát nhiều ánh sáng nhất trên một đơn vị bước sóng ở bước sóng nào? (@eq:spc-wien)
4. Tìm năng lượng cần để nâng electron của hiđrô từ $n = 1$ lên $n = 2$, và để bứt nó ra khỏi $n = 1$. (@eq:spc-levels)
5. Một ngôi sao có cùng bán kính với Mặt Trời và nhiệt độ hiệu dụng gấp đôi. Độ trưng của nó gấp bao nhiêu lần độ trưng của Mặt Trời? (@eq:str-luminosity-radius)
:::

## Dự đoán

Trước khi đọc tiếp, hãy ghi lại câu trả lời của em. Chọn ngẫu nhiên một ngôi sao trong vòng $\qty{100}{pc}$ quanh Mặt Trời. Nhiều khả năng nó nóng hơn hay lạnh hơn Mặt Trời, sáng hơn hay mờ hơn? Sirius (sao Thiên Lang) là ngôi sao sáng nhất trên bầu trời đêm: nó có phải là một loại sao phổ biến không? Một ngôi sao có nhiệt độ của Mặt Trời và phát ra công suất gấp 100 lần. Nó lớn hơn Mặt Trời bao nhiêu lần? @sec:hrd-the-diagram trả lời cả ba câu.
