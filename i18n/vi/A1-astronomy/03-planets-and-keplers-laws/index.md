---
title: Các hành tinh và các định luật Kepler
source: content/A1-astronomy/03-planets-and-keplers-laws/index.md
source_hash: "82ec4800"
translator: agent:m1ch08
reviewed_by: ""
---

::: figure fig:kep-opening {fig=a1-03-opening width=1}
Vòng nghịch hành của Sao Hỏa năm 2024 và 2025, giữa các sao của chòm Song Tử và chòm Cự Giải, với hướng đông ở bên trái. Đường đi chạy từ ngày 1 tháng 10 năm 2024 đến ngày 31 tháng 5 năm 2025, với một chấm vào ngày đầu của mỗi tháng. Sao Hỏa đi về phía đông đến ngày 7 tháng 12 năm 2024, rồi về phía tây qua lần xung đối ngày 16 tháng 1 năm 2025, và lại về phía đông sau ngày 24 tháng 2 năm 2025. Các vị trí lấy từ JPL Horizons [@horizons2026] và các sao từ Bright Star Catalogue [@hoffleit1991].
:::

Hãy theo dõi Sao Hỏa vào những buổi tối trời quang suốt mùa đông năm 2024 và 2025: nó di chuyển giữa các sao, như Mặt Trăng và Mặt Trời, về phía đông từ đêm này sang đêm khác. Tháng 10 năm 2024 nó ở chòm Song Tử, mọc ở phía đông trước nửa đêm. Đầu tháng 12 nó đi chậm lại gần cụm Tổ Ong, cụm sao mờ trong chòm Cự Giải, và ngày 7 tháng 12 nó đứng yên. Sau đó nó đi lùi, về phía tây, trong mười một tuần, qua Pollux, và sáng hơn mọi ngôi sao trừ Sirius. Ngày 24 tháng 2 năm 2025 nó lại đứng yên, và sau đó tiếp tục đi về phía đông như trước. @fig:kep-opening vẽ vòng đi đó. Người Hy Lạp gọi những đốm sáng như thế là *planetes*, những kẻ lang thang. Năm trong số chúng có thể thấy được mà không cần kính thiên văn, và mỗi cái vẽ những vòng riêng của nó.

Trong mười bốn thế kỉ, các nhà thiên văn vẽ các vòng đó bằng những đường tròn chồng lên đường tròn quanh Trái Đất. Copernicus đặt Mặt Trời ở tâm, và các vòng trở thành một hệ quả phụ của chính chuyển động của chúng ta: Trái Đất, trên quỹ đạo bên trong nhanh hơn, vượt qua Sao Hỏa. Với Mặt Trời ở tâm, ông cũng tìm được kích thước của mỗi quỹ đạo theo đơn vị là quỹ đạo của Trái Đất, chỉ từ các góc và các khoảng thời gian. Các quỹ đạo của ông vẫn là đường tròn. Kepler, với hai mươi năm số đo của Tycho Brahe, tìm ra rằng chúng là những hình elip và tìm ra ba định luật mang tên ông. Câu hỏi của chương này là: Kepler đã tìm ra các hình elip trong những con số của Tycho như thế nào? Chương 12 của M1 suy ra các định luật Kepler từ định luật vạn vật hấp dẫn của Newton. Chương này không suy ra lại chúng. Nó đi theo công việc trên bầu trời đã dẫn đến chúng, và dùng chúng để đo Hệ Mặt Trời và để cân Mặt Trời và các hành tinh.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích các vòng nghịch hành của Sao Hỏa bằng chuyển động của Trái Đất, và tìm chu kì thiên văn của một hành tinh từ chu kì giao hội của nó;
- tìm khoảng cách từ các hành tinh đến Mặt Trời từ các ly giác cực đại của chúng và từ thời gian giữa xung đối và vị trí vuông góc, như Copernicus đã làm;
- dùng ba định luật Kepler, đã chứng minh trong Chương 12 của M1, cho các hành tinh, các vệ tinh và các thiên thể nhỏ của Hệ Mặt Trời;
- theo dõi phép đo đơn vị thiên văn từ các lần Sao Kim đi qua đĩa Mặt Trời đến radar và đến giá trị chính xác của nó năm 2012;
- cân Mặt Trời, Sao Mộc và Trái Đất từ quỹ đạo của các thiên thể đi kèm chúng;
- cân Sao Mộc từ các vệ tinh mà bạn quan sát bằng ống nhòm trong một tuần.

## Bạn đã sẵn sàng chưa?

Chương này dùng tam giác vuông, tiếp tuyến của một đường tròn, đồ thị logarit, hoàng đạo của Chương 1, hai loại tháng của Chương 2 và các định luật Kepler của M1. Hãy thử làm các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được nêu sau câu hỏi đó.

::: check chk:kep-ready
1. Một đường tròn có bán kính $\qty{3.0}{cm}$, và một điểm nằm cách tâm của nó $\qty{5.0}{cm}$. Một đường thẳng từ điểm đó tiếp xúc với đường tròn. Góc giữa đường thẳng này và bán kính tới tiếp điểm bằng bao nhiêu, và đoạn thẳng từ điểm đó đến đường tròn dài bao nhiêu? (math3:S16)
2. Tìm góc $\theta$ giữa $\qty{0}{°}$ và $\qty{90}{°}$ có $\cos\theta = 0{,}50$, và góc có $\sin\theta = 0{,}72$. (math3:S19)
3. Hoàng đạo là gì, và mỗi ngày Mặt Trời đi dọc theo nó khoảng bao nhiêu độ? (@sec:sky-sun-year)
4. Viết hệ thức giữa tháng thiên văn, tháng giao hội và năm, và nói vì sao tháng giao hội dài hơn. (@eq:ems-synodic)
5. Một thiên thể đi quanh Mặt Trời trên một đường tròn bán kính $\qty{4}{au}$. Theo định luật thứ ba của Kepler, chu kì của nó là bao nhiêu năm? (M1, @law:kepler-third-circular)
6. Trên hệ trục có thang logarit ở cả hai trục, đồ thị của $y = x^{3/2}$ trông như thế nào? (math3:S18)
:::

## Dự đoán

Sao Hỏa ở vị trí xung đối, đối diện với Mặt Trời trên bầu trời, vào ngày 16 tháng 1 năm 2025. Nó mất 687 ngày để đi một vòng quanh Mặt Trời, và Trái Đất mất 365 ngày.

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Khi nào Sao Hỏa lại đến vị trí xung đối: sau 365 ngày, sau 687 ngày, hay sau một khoảng thời gian khác? Câu trả lời có giống như thế với Sao Mộc, thiên thể mất 12 năm để đi quanh Mặt Trời, không? Và Sao Hỏa ở đâu vào lúc giữa vòng nghịch hành của nó, gần Mặt Trời trên bầu trời hay đối diện với nó? @sec:kep-wanderers trả lời các câu hỏi đó.
