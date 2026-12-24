---
title: Kiểm tra cột mốc
source: content/T1-thermal-physics/99-back/03-t1-milestone-check.md
source_hash: "4e7f2a2e"
translator: agent
reviewed_by: ""
---

Hai bài thực hành mang hai nguyên lí của cuốn sách này. Một bài theo dõi entropy của nước đá khi nó tan. Bài kia cho một động cơ chạy trên một cốc nước nóng và hỏi nó còn cách giới hạn của nguyên lí thứ hai bao xa. Trang này ghép chúng lại. Hãy làm từng bước trên giấy trước khi đọc kết quả. Nếu một bước khó, hãy đọc lại mục trong ngoặc.

Các số của hai bài thực hành là số đọc mô phỏng, không phải một phép đo. Hãy thay chúng bằng số liệu của chính bạn.

## Entropy của nước đá đang tan

*Ẩn nhiệt.* Nước ấm trong một bình giữ nhiệt nguội từ $T_1$ xuống $T_\mathrm{f}$, làm tan khối lượng nước đá $m$ và làm ấm phần nước tan ra. Nguyên lí thứ nhất cho phương trình cân bằng @eq:ent-lab-balance. Năm lần đo, vẽ thành nhiệt lượng theo khối lượng, cho độ dốc \qty{323(2)}{kJ/kg}. Nhiệt rò qua bình làm nó giảm \qty{1}{\%}, nên $L = \qty{327(6)}{kJ/kg}$ (@lab:ent-ice-fusion).

*Entropy.* Nước đá nhận toàn bộ nhiệt lượng này ở \qty{273.15}{K}, nên mỗi kilôgam nhận thêm
$$ \frac{L}{T} = \frac{\qty{327(6)}{kJ/kg}}{\qty{273.15}{K}} = \qty{1.20(2)}{kJ/(kg.K)} . $$

*So sánh.* Feistel và Wagner cho \qty{333.4}{kJ/kg} và \qty{1.221}{kJ/(kg.K)} với nước đá ở áp suất thường [@feistel2006]. Ẩn nhiệt của ta thấp hơn \qty{6}{kJ/kg}, khoảng một độ bất định chuẩn. Vậy hai kết quả khớp nhau. Độ lệch cũng có dấu đúng như ta chờ đợi, vì nước bám trên viên đá làm kết quả nhỏ đi.

*Nguyên lí thứ hai.* Trong lần đo với \qty{99}{g} nước đá, nước đá nhận \qty{118.1}{J/K}, và phần nước tan ra nhận thêm \qty{13.2}{J/K} khi ấm lên. Nước ấm và bình mất \qty{121.5}{J/K}. Tổng là \qty{+9.8}{J/K}. Năng lượng chỉ chuyển từ chỗ này sang chỗ khác, còn entropy đã sinh ra (@sec:ent-increase).

## Động cơ và giới hạn của nó

*Giới hạn.* Lúc bắt đầu @lab:eng-stirling, nước ở \qty{80.0}{°C} và tấm trên ở \qty{29.75}{°C}. Không động cơ nào chạy giữa hai nhiệt độ này vượt được
$$ \eta_\mathrm{C} = 1 - \frac{\qty{302.90}{K}}{\qty{353.15}{K}} = 0.142 . $$
Đây là một cận trên. Đầu đo đọc nhiệt độ của nước, còn tấm dưới nguội hơn vài kelvin. Nếu nó nguội hơn \qty{3}{K}, giới hạn là $0{,}135$ (@sec:eng-carnot).

*Động cơ.* Khí trong động cơ đồ chơi đi từ \qty{80}{cm^3} đến \qty{82}{cm^3} rồi trở lại. Với một bộ hồi nhiệt hoàn hảo, chu trình lí tưởng của nó đạt $\eta_\mathrm{C}$. Khi không có bộ hồi nhiệt, tấm nóng còn phải làm nóng khí trong mỗi vòng. Khi đó @ex:eng-toy, tính lại cho hai nhiệt độ này, cho $\eta = 0{,}0092$. Đó là một phần mười lăm của giới hạn.

*Ma sát.* Tốc độ quay giảm theo một đường thẳng cùng với độ chênh nhiệt độ, và xuống tới không ở $\Delta T_0 = \qty{7.8(4)}{K}$. Vậy lúc bắt đầu, ma sát khô lấy đi phần $7{,}8/50{,}25 = 0{,}16(1)$ của công lí tưởng. Bảng sau tóm tắt lại.

| | không có bộ hồi nhiệt | bộ hồi nhiệt hoàn hảo |
| --- | --- | --- |
| chu trình lí tưởng | 0,0092 | 0,142 |
| sau khi trừ ma sát khô | 0,0078 | 0,120 |

Một món đồ chơi loại này có bộ hồi nhiệt kém, nên giá trị thật của nó nằm giữa hai cột, và nhiều khả năng gần cột đầu. Bài thực hành không cho biết nó nằm ở đâu. Muốn biết, bạn phải đo nhiệt lượng rời khỏi nước và công của động cơ, mà động cơ này chẳng kéo gì ngoài không khí. Điều mà bài thực hành cho thấy là dấu vết của nguyên lí thứ hai. Mỗi tổn hao đẩy động cơ xuống thấp hơn giới hạn, và không tổn hao nào nâng nó lên.

## Tự kiểm tra

1. Vì sao ta chia ẩn nhiệt cho \qty{273.15}{K} mà không chia cho nhiệt độ của nước ấm?
2. Bạn lại cho động cơ chạy trên nước ở \qty{80}{°C} và đặt một túi nước đá lên tấm trên, nên tấm này ổn định ở \qty{10}{°C}. Tìm giới hạn Carnot, và phần của công lí tưởng mà ma sát khô lấy đi.
3. Động cơ đồ chơi không kéo gì, nên cuối cùng mọi nhiệt lượng nó lấy từ nước đều đi vào căn phòng. Tìm entropy sinh ra khi \qty{1.00}{kJ} đi từ \qty{353.15}{K} đến \qty{302.90}{K}. Nhân nó với \qty{302.90}{K}. Bạn thấy gì?

Đáp án. 1. Entropy mà nước đá nhận bằng nhiệt lượng của nó chia cho nhiệt độ của chính nó. Nước đá ở nguyên \qty{273.15}{K} cho đến khi mẩu cuối cùng tan hết. Entropy mà nước ấm mất đi thì dùng nhiệt độ của nước ấm. 2. Giới hạn là $1 - 283{,}15/353{,}15 = 0{,}198$. Ma sát lấy đi $7{,}8/70 = 0{,}11$, một phần nhỏ hơn trước. 3. Căn phòng nhận \qty{3.301}{J/K} và nước mất \qty{2.832}{J/K}, nên \qty{0.470}{J/K} sinh ra. Nhân với \qty{302.90}{K} ta được \qty{142}{J}. Đó là công mà một động cơ Carnot đã có thể sinh ra từ cùng nhiệt lượng ấy (@eq:ent-lost-work).
