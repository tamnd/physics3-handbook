---
title: "Thực hành: cốc nước nguội dần"
source: content/T1-thermal-physics/05-heat-transfer/06-htr-cup-lab.md
source_hash: "36e9d559"
translator: agent
reviewed_by: ""
---

Hơi nước bốc lên từ cốc trà, và làn hơi ấy có giá của nó. Mỗi gam nước bay hơi mang theo hơn \qty{2}{kJ}, phần năng lượng cần để tách các phân tử ra khỏi chất lỏng. Bao nhiêu phần sự nguội là do bay hơi, bao nhiêu là do các cách truyền nhiệt của chương này? Đậy nắp một trong hai cốc giống nhau, và sự khác biệt sẽ trả lời (@fig:htr-lab-setup).

::: figure fig:htr-lab-setup {fig=t1-05-lab-setup width=0.95}
Hai cốc của @lab:htr-cup-cooling, mỗi cốc có một đầu đo ở giữa khối nước. Nắp giữ hơi nước lại. Cả hai đầu đo nối với một Arduino, và mỗi phút nó in ra hai nhiệt độ.
:::

::: lab lab:htr-cup-cooling (Cốc nước nguội dần) {kind=home kit=maker}
*Mục tiêu.* Ghi lại sự nguội của hai cốc nước nóng giống nhau, một cốc có nắp. Khớp định luật làm nguội Newton với cốc thứ nhất. Tìm phần nhiệt mà cốc thứ hai mất do bay hơi.

*Dụng cụ.* Bạn cần hai cốc thủy tinh hoặc sứ giống nhau, một chiếc nắp bằng nhựa hoặc bần đậy kín được một cốc, và một ấm đun nước. Để đo, lấy hai đầu đo DS18B20 và Arduino của @lab:tem-jar-zero. Thêm một cái cân nhà bếp, hai miếng gỗ, một nhiệt kế đo nhiệt độ phòng và một chiếc đồng hồ. Cho bước cuối, bạn cần thêm nhiệt kế hồng ngoại, một chiếc chảo thép sáng bóng và ít băng giấy.

*Các bước.*

1. Nạp chương trình của @lab:tem-jar-zero, và cho nó in cả hai nhiệt độ mỗi phút một lần. Đặt cả hai đầu đo vào cùng một cốc nước trong năm phút, và ghi lại độ lệch giữa chúng. Về sau trừ độ lệch này khỏi số đọc của đầu đo thứ hai.
2. Đục một lỗ trên nắp cho đầu đo thứ nhất. Kẹp đầu đo thứ hai sao cho đầu của nó treo giữa cốc kia và không chạm thành cốc.
3. Cân hai cốc khi còn rỗng. Đặt chúng lên hai miếng gỗ, cách nhau \qty{30}{cm}, xa cửa sổ và xa mọi luồng gió.
4. Đun nước tới khoảng \qty{80}{°C}, không nóng hơn. Rót vào mỗi cốc \qty{250}{g}, và đậy nắp cốc thứ nhất.
5. Chờ hai phút cho cốc nóng bằng nước, rồi ghi số đọc trong \qty{90}{min}. Đừng lại gần bàn, vì người đi ngang qua sẽ khuấy động không khí.
6. Cuối cùng cân lại cốc để hở. Ghi nhiệt độ phòng lúc đầu và lúc cuối.
7. Rót nước nóng vào chảo thép. Đo mặt ngoài sáng bóng bằng nhiệt kế hồng ngoại, rồi dán một mẩu băng giấy lên đó và đo băng giấy. Đo nước bằng một đầu đo.

::: safety
Nước ở \qty{80}{°C} gây bỏng. Đặt hai cốc ở giữa một chiếc bàn vững, xa tầm tay trẻ em. Để dây cáp ở nơi không ai vướng phải. Nhiều nhiệt kế hồng ngoại đánh dấu điểm đo bằng tia laser. Đừng bao giờ chĩa nó vào mắt. Trên chiếc chảo sáng bóng, tia laser bị hắt trở lại, nên hãy cầm máy nghiêng và nhìn từ phía sau máy.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc dưới đây là mô phỏng, không phải đo thật. Chúng ứng với \qty{0.25}{kg} nước trong mỗi cốc, cốc thủy tinh của @ex:htr-tea và căn phòng ở $T_\mathrm{a} = \qty{21.0}{°C}$. Mỗi số được làm tròn theo bước của đầu đo, \qty{0.0625}{K} [@maxim2019ds18b20]. Bảng ghi số đọc cứ mười phút một lần.

| $t$ (min) | có nắp (°C) | để hở (°C) |
| --- | --- | --- |
| 0 | 74,06 | 72,94 |
| 10 | 67,31 | 62,50 |
| 20 | 61,63 | 54,69 |
| 30 | 56,63 | 48,75 |
| 40 | 52,25 | 43,88 |
| 50 | 48,44 | 40,00 |
| 60 | 44,88 | 36,81 |
| 70 | 41,94 | 34,19 |
| 80 | 39,44 | 32,00 |
| 90 | 37,13 | 30,13 |

Cốc để hở bắt đầu thấp hơn một độ, vì nó đã mất nhiều nhiệt hơn trong lúc hai cốc nóng lên.

*Cốc có nắp.* Theo định luật Newton (@eq:htr-cooling), lôgarit của phần vượt giảm theo một đường thẳng,
$$ \ln\frac{T - T_\mathrm{a}}{\qty{1}{K}} = \ln\frac{T_0 - T_\mathrm{a}}{\qty{1}{K}} - \frac{t}{\tau} . $$ {#eq:htr-lab-line}
Các số đọc đúng là như thế (@fig:htr-lab-curves). Độ dốc theo phương pháp bình phương tối thiểu cho $\tau = \qty{75.7}{min}$. Nhiệt dung của nước và thủy tinh là \qty{1270}{J/K}, như ở @ex:htr-tea. Vậy $hA = C/\tau = \qty{0.280}{W/K}$. Cứ mỗi kelvin cao hơn căn phòng, cốc mất hơn một phần tư oát một chút, do đối lưu và bức xạ cộng lại. Riêng phép khớp thì chính xác tới \qty{0.1}{\%}. Nhiệt dung thì không, vì một phần thủy tinh nguội hơn nước, và nó làm kết quả bất định chừng \qty{5}{\%}.

::: figure fig:htr-lab-curves {fig=t1-05-lab-curves width=1 interactive=htr-cooling-fit}
Số đọc mô phỏng của @lab:htr-cup-cooling, cứ năm phút một lần. (a) Nhiệt độ của hai cốc, cùng đường khớp theo định luật Newton với cốc có nắp. (b) Lôgarit của phần vượt so với căn phòng. Cốc có nắp cho một đường thẳng, còn các điểm của cốc để hở cong ra khỏi nó. Trong hình động, bạn tự chỉnh đường khớp.
:::

*Cốc để hở.* Các điểm của nó nằm trên một đường cong. Lúc đầu chúng giảm dốc, với hằng số thời gian 44 phút trong mười phút đầu, còn về cuối là 54 phút. Không có $\tau$ nào khớp được tất cả, nên ở đây @eq:htr-cooling không đúng. Định luật đòi hỏi tốc độ mất nhiệt tăng tỉ lệ với phần vượt, mà sự bay hơi tăng nhanh hơn thế. Nước nóng bay hơi mạnh hơn nước ấm rất nhiều, như Chương 12 sẽ cho thấy.

*Phần của sự bay hơi.* Hai cốc đựng cùng lượng nước, và thành cốc tỏa nhiệt vào cùng một không khí. Vì vậy ta không so chúng ở cùng một lúc, mà ở cùng một nhiệt độ. Ở \qty{67.5}{°C}, cốc để hở nguội \qty{1.05}{K/min}, đó là độ dốc trong mười phút đầu. Ở nhiệt độ ấy, cốc kia nguội $(67{,}5 - 21{,}0)/75{,}7 = \qty{0.61}{K/min}$. Phần còn lại, \qty{0.43}{K/min}, là do bay hơi: \qty{41}{\%} tổng số. Làm như thế ở các nhiệt độ thấp hơn, ta thấy phần này giảm còn \qty{32}{\%} ở \qty{52}{°C} và \qty{28}{\%} ở \qty{35}{°C} (@fig:htr-lab-share).

::: figure fig:htr-lab-share {fig=t1-05-lab-share width=0.85}
Tốc độ nguội của cốc để hở theo nhiệt độ của nó, tính từ độ dốc của số đọc mô phỏng trong từng khoảng mười phút. Đường đứt nét là cốc có nắp, $(T - T_\mathrm{a})/\tau$. Khoảng cách giữa hai bên là phần nguội do bay hơi.
:::

::: simulation sim:htr-cooling (Hai mô hình cho một bảng ghi) {sim=cooling}
Chương trình `sims/T1/cooling` đọc bảng ghi từng phút của hai cốc và khớp hai mô hình với mỗi đường cong. Mô hình thứ nhất là định luật Newton. Mô hình thứ hai thêm phần mất do bay hơi, tỉ lệ với hiệu giữa áp suất hơi của nước và áp suất của hơi nước trong phòng. Mô hình này không có công thức nghiệm, nên chương trình đi dọc đường cong theo từng bước nhỏ. Cốc có nắp chỉ cần định luật Newton. Phép khớp cho $\tau = \qty{75.7}{min}$, và các số đọc tản mát quanh nó \qty{0.04}{K}. Ở cốc này, mô hình thứ hai không thấy sự bay hơi nào. Với cốc để hở, định luật Newton lệch khỏi số đọc trung bình \qty{0.41}{K}, gấp mười lần độ tản mát của đầu đo. Thêm sự bay hơi vào thì độ lệch chỉ còn \qty{0.04}{K}. Khi đó phần mất vào không khí là \qty{0.279}{W/K}, lệch chưa tới một phần trăm so với cốc kia. Phần của sự bay hơi là \qty{43}{\%} ở \qty{69}{°C} và giảm còn \qty{28}{\%} ở gần \qty{35}{°C}. Dưới mức đó, theo mô hình, nó lại tăng, tới \qty{37}{\%} ở \qty{25}{°C}. Gần nhiệt độ phòng, thành cốc hầu như không mất nhiệt nữa, nhưng nước vẫn bay hơi vào không khí mới chỉ ẩm một nửa. Hãy đưa bảng ghi của chính bạn vào chương trình bằng cờ `-log`, nhiệt độ phòng bằng `-ta`, nhiệt dung bằng `-c` và độ ẩm bằng `-rh`.
:::

*Chỗ dễ sai.* Chỉ so được hai tốc độ nếu thành của hai cốc tỏa nhiệt như nhau. Luồng gió, cốc khác loại hay cốc đặt cạnh cửa sổ đều làm hỏng điều đó. Hãy chuyển nắp từ cốc này sang cốc kia rồi làm lại: kết quả phải đi theo chiếc nắp. Độ lệch của đầu đo đáng kể hơn về cuối, khi phần vượt đã nhỏ. Sai số \qty{0.5}{K} làm phần vượt sai \qty{1}{\%} lúc đầu và \qty{5}{\%} ở \qty{31}{°C}. Chiếc cân cho một cách kiểm tra độc lập, và @exr:htr-lab-scale sẽ làm phép tính đó.

*Chiếc chảo.* Trong lần chạy mô phỏng của ta, đầu đo chỉ \qty{70.0}{°C} trong nước. Nhiệt kế hồng ngoại chỉ \qty{69}{°C} trên băng giấy và \qty{29}{°C} trên thép trần. Theo phép cân bằng ở @sec:htr-radiation, với máy đặt ở 0,95,
$$ \varepsilon = 0.95 \times \frac{302.15^4 - 294.15^4}{343.15^4 - 294.15^4} = 0.13 , $$
giá trị này nằm trong khoảng của thép không gỉ đánh bóng trong bảng.

*Bài thực hành cho thấy gì.* Hãy đặt một chiếc đĩa lên cốc. Khi trà còn nóng, chiếc đĩa bớt đi từ một phần ba đến hai phần năm lượng nhiệt mất. Đối lưu và bức xạ từ thành cốc lấy đi phần còn lại.

::: check chk:htr-cup-lab
1. Vì sao ta so hai cốc ở cùng nhiệt độ mà không ở cùng thời điểm?
2. Dùng bảng để tìm xem mỗi cốc mất bao lâu để nguội từ \qty{61.6}{°C} xuống \qty{48.5}{°C}.
3. Ai đó chỉ rót đầy một nửa cốc có nắp. Hằng số thời gian của nó dài hơn hay ngắn hơn, và vì sao?
4. Cả hai cốc để trên bàn tới hôm sau. Nước trong cốc có nắp đi tới nhiệt độ nào? Cốc để hở có dừng ở cùng nhiệt độ ấy không?
:::
