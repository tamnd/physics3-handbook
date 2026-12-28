---
title: Các phương pháp tích phân Hamilton
source: content/F5-computational-physics/07-hamiltonian-integrators/index.md
source_hash: "c80ac4d2"
translator: agent
reviewed_by: ""
---

::: figure fig:ham-opening {fig=f5-07-opening width=1}
Trái Đất quay quanh một Mặt Trời đứng yên, xuất phát từ điểm cận nhật với tâm sai 0,0167 và được tính với 32 bước mỗi năm. RK4 tính lực bốn lần mỗi bước, còn phương pháp nhảy cóc chỉ một lần. (a) Bán trục lớn $a$, suy ra từ năng lượng, theo thời gian trên thang logarit. Quỹ đạo của RK4 co dần cho đến khi sụp đổ vào thập niên 2140, nơi đường cong của nó dừng lại. Quỹ đạo của phương pháp nhảy cóc giữ $a$ lệch khỏi 1 au không quá 0,1 phần trăm. (b) Độ lớn lớn nhất của $E/E_0 - 1$ trong mỗi năm, trên thang logarit ở cả hai trục. Sai số của RK4 tăng tỉ lệ với thời gian. Sai số của phương pháp nhảy cóc luôn dưới $10^{-3}$.
:::

Năm 1989, Jacques Laskar theo dõi tám hành tinh trong 200 triệu năm [@laskar1989]. Ông nhận thấy chuyển động của chúng là hỗn loạn. Hai Hệ Mặt Trời xuất phát gần như giống hệt nhau cứ khoảng 5 triệu năm lại tách xa nhau thêm $e$ lần. Hai mươi năm sau, ông cùng Mickaël Gastineau theo dõi 2501 Hệ Mặt Trời, mỗi hệ trong 5 tỉ năm [@laskar2009]. Quỹ đạo ban đầu của Sao Thủy trong các lần chạy lệch nhau từng nấc 0,38 mm. Trong khoảng 1 phần trăm số lần chạy, quỹ đạo của Sao Thủy trở nên dẹt đến mức nó có thể va vào Sao Kim hoặc Mặt Trời.

Một lần chạy dài 5 tỉ năm phải theo Trái Đất qua 5 tỉ vòng quỹ đạo, và Sao Thủy qua 20 tỉ vòng. Một phương pháp làm mất một phần triệu năng lượng sau mỗi vòng sẽ mất sạch năng lượng từ lâu trước khi lần chạy kết thúc. Laskar và Gastineau dùng một kiểu bước được xây dựng riêng cho những lần chạy như thế. Sai số năng lượng của nó bị chặn, chứ không tăng theo độ dài lần chạy.

Chương này so sánh hai kiểu bước như vậy trên Trái Đất, với Mặt Trời đứng yên và không có hành tinh nào khác. RK4, phương pháp bậc 4 của Chương 6 (@sec:ode-runge-kutta), đi 32 bước mỗi năm. Như vậy là 128 lần tính lực mỗi năm. Phương pháp nhảy cóc cũng đi 32 bước cùng độ dài, mỗi bước một lần tính lực. Nó chỉ là một phương pháp bậc 2, và không hề chăm chút cho từng bước riêng lẻ như RK4.

@fig:ham-opening cho thấy kết quả. Sau 1000 năm, RK4 đã thu nhỏ quỹ đạo còn $a = 0{,}933$ au. Ở quỹ đạo nhỏ hơn, một năm của hành tinh ngắn hơn, nên mỗi vòng có ít bước hơn và sự hao hụt càng nhanh. Vào thập niên 2140 quỹ đạo sụp đổ, và một lần đi sát Mặt Trời ném Trái Đất sang một elip dài. Năm 2169, lần đi sát thứ hai ném nó ra khỏi Hệ Mặt Trời. Phương pháp nhảy cóc, chỉ với một phần tư khối lượng tính toán, giữ Trái Đất lệch khỏi 1 au không quá 0,1 phần trăm trong 100 000 năm.

Vậy chương này đặt câu hỏi: vì sao RK4 làm Trái Đất văng khỏi quỹ đạo, trong khi một phương pháp đơn giản hơn lại giữ được nó? Câu trả lời không nằm ở độ lớn sai số của một bước. Nó nằm ở việc bước tính làm gì với cả một mảng trạng thái. Phương trình Hamilton chi phối mọi hệ cơ học không có ma sát, và chúng dời một mảng trạng thái đi mà không làm thay đổi diện tích của nó. Phương pháp nhảy cóc cũng giữ diện tích đó, còn RK4 thì không.

@sec:ham-phase-space vẽ chuyển động trong mặt phẳng của vị trí và động lượng, và chứng tỏ rằng chuyển động thật giữ nguyên diện tích trong mặt phẳng ấy. @sec:ham-leapfrog dựng phương pháp nhảy cóc từ các cú hích và các bước trôi, rồi tính ma trận của một bước. @sec:ham-energy theo dõi năng lượng qua một triệu chu kì. Mục ấy tìm ra một năng lượng ở gần mà phương pháp nhảy cóc giữ gần như đúng tuyệt đối, gọi là hàm Hamilton bóng. @sec:ham-orbits quay lại quỹ đạo của Trái Đất, đo độ quay của điểm cận nhật trên quỹ đạo tính được, và thử một bước thay đổi dọc theo quỹ đạo. @sec:ham-reversal cho phương pháp nhảy cóc chạy ngược thời gian và biến điều đó thành một phép kiểm tra. Ở @sec:ham-pendulum-lab, một chiếc điện thoại thả từ góc 90 độ được dùng để kiểm tra chu kì mà phương pháp nhảy cóc tính ra. Chương khép lại với bốn ý nghĩ sai về những lần chạy dài.

## Mục tiêu

Sau chương này, bạn có thể:

- viết chuyển động của một hệ không ma sát dưới dạng phương trình Hamilton, và vẽ nó trong không gian pha;
- phát biểu định lí Liouville, và kiểm tra một bước có giữ diện tích hay không qua định thức của ma trận của nó;
- dựng phương pháp nhảy cóc từ các cú hích và các bước trôi, dưới ba dạng tương đương của nó, và nêu bậc cùng chi phí của nó;
- tính ma trận của một bước của một phương pháp trên dao động tử, và từ đó tìm bước ổn định lớn nhất;
- phân biệt sự trôi của năng lượng với một sai số bị chặn, và dự đoán từng loại qua một lần chạy dài;
- tìm hàm Hamilton bóng của phương pháp nhảy cóc trên dao động tử, và nêu khi nào các hệ khác có hàm Hamilton bóng;
- đo độ quay của điểm cận nhật trên một quỹ đạo tính được, và chọn bước giữ độ quay ấy dưới một giới hạn;
- kiểm tra một chương trình bằng cách chạy tới rồi chạy lui, và giải thích vì sao một bước chọn theo trạng thái làm hỏng phép kiểm tra;
- tìm chu kì và biên độ của một dao động lớn từ bản ghi của con quay hồi chuyển, và so chúng với phương pháp nhảy cóc.

## Bạn đã sẵn sàng chưa?

Chương này dùng RK4 và phương pháp Euler của Chương 6 (@sec:ode-first-order và @sec:ode-runge-kutta). Chương cũng dùng năng lượng của lò xo, diện tích hình bình hành viết dưới dạng định thức, và năng lượng của một quỹ đạo Kepler. Hãy thử trả lời các câu hỏi sau.

::: check chk:ham-ready
1. Dao động tử $\ddot q = -q$ xuất phát tại $q = 1$ với $\dot q = 0$. Năng lượng $(\dot q^2 + q^2)/2$ của nó bằng bao nhiêu? Điểm $(q, \dot q)$ vạch nên đường cong nào?
2. Thực hiện một bước Euler cho cùng dao động tử đó với $h = 0{,}1$. Đại lượng $q^2 + \dot q^2$ thay đổi theo thừa số nào?
3. Hai vectơ $(1, -0{,}5)$ và $(0{,}5, 1)$ dựng nên một hình bình hành. Diện tích của nó bằng bao nhiêu?
4. Một hành tinh chuyển động quanh Mặt Trời trên quỹ đạo có bán trục lớn $a = 1$ au, với $GM = 4\pi^2\ \mathrm{au^3/yr^2}$. Năng lượng trên một đơn vị khối lượng của nó là $E = -GM/(2a)$. Hỏi $E$ bằng bao nhiêu?
:::

## Dự đoán

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn. (1) Phương pháp Euler theo dao động tử trong một chu kì với 64 bước. Năng lượng ở cuối gần như không đổi, lớn hơn 10 phần trăm, hay lớn hơn 85 phần trăm? (2) RK4 theo dao động tử trong một triệu chu kì, với 64 bước mỗi chu kì. Phần năng lượng còn lại là bao nhiêu: gần như toàn bộ, khoảng một nửa, hay gần như không còn gì? (3) Phương pháp nhảy cóc làm đúng như vậy. Năng lượng của nó lệch không quá 0,3 phần trăm, trôi đi 10 phần trăm, hay tăng vọt không kiểm soát? (4) Chuyển động thật của một con lắc mang theo một đĩa nhỏ các trạng thái trong mặt phẳng $q$, $p$. Đĩa bị kéo dài và uốn cong. Diện tích của nó tăng, giảm hay giữ nguyên? @sec:ham-phase-space, @sec:ham-leapfrog và @sec:ham-energy cho câu trả lời, và @exr:ham-predict-check đề nghị bạn kiểm tra lại câu trả lời của mình.
