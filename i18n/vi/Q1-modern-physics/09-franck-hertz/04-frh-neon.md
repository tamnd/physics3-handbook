---
title: Neon và các dải sáng của nó
source: content/Q1-modern-physics/09-franck-hertz/04-frh-neon.md
source_hash: ""
translator: agent
reviewed_by: ""
---

Thuỷ ngân cần một cái lò, vì ở nhiệt độ phòng hơi của nó rất loãng. Neon vốn đã là chất khí, nên ống neon hoạt động ngay trên mặt bàn. Nó còn cho thấy điều mà ống thuỷ ngân che giấu: những chỗ nguyên tử bị kích thích thì phát sáng, và bạn có thể đếm chúng bằng mắt.

## Các mức của neon

Nguyên tử neon có mười electron, và lớp ngoài cùng 2p của nó đã đầy. Muốn nâng một electron trong đó lên cần nhiều năng lượng hơn hẳn so với thuỷ ngân. Các mức kích thích thấp nhất họp thành hai nhóm, @fig:frh-ne-levels. Trong nhóm thứ nhất, một electron đã chuyển từ 2p lên 3s, viết là $2p^5\,3s$. Bốn mức của nhóm này nằm giữa 16,619 và $\qty{16.848}{eV}$. Trong nhóm thứ hai, electron chuyển lên 3p, viết là $2p^5\,3p$, với mười mức nằm giữa 18,382 và $\qty{18.966}{eV}$ [@kramida2026]. Giới hạn ion hoá nằm ở $\qty{21.565}{eV}$. Dưới $\qty{16.6}{eV}$, electron chỉ có thể nảy khỏi nguyên tử neon.

::: figure fig:frh-ne-levels {fig=q1-09-ne-levels width=1}
Các mức thấp nhất của nguyên tử neon, theo Cơ sở dữ liệu Phổ nguyên tử của NIST [@kramida2026]. (a) Một va chạm nâng nguyên tử lên một mức 3p (mũi tên nét đứt). Nguyên tử rơi xuống một mức 3s và phát ánh sáng nhìn thấy, rồi từ 3s xuống trạng thái cơ bản và phát ánh sáng tử ngoại $\qty{73.6}{nm}$. (b) Hai nhóm mức được phóng to, cùng ba vạch nhìn thấy. Bước sóng của chúng tính bằng nanômét trong không khí.
:::

Nguyên tử neon ở một mức 3p rơi xuống một mức 3s và phát một photon từ 1,8 đến $\qty{2.1}{eV}$. Đó là các vạch đỏ, cam và vàng của neon, thứ ánh sáng của biển hiệu đèn neon. Vạch mạnh nhất trong danh sách NIST nằm ở $\qty{692.95}{nm}$ trong không khí. Vạch sáng nhất trong vùng vàng nằm ở $\qty{585.25}{nm}$, đi từ mức 3p cao nhất ở $\qty{18.966}{eV}$ xuống mức 3s cao nhất ở $\qty{16.848}{eV}$. Mỗi mức mang một số $J$, mà Tập Q2 giải thích là thước đo mômen động lượng của mức. Hai mức 3s có $J = 1$ rơi xuống trạng thái cơ bản và phát ánh sáng tử ngoại 73,59 và $\qty{74.37}{nm}$. Không khí và thuỷ tinh hấp thụ ngay ánh sáng ấy. Hai mức 3s còn lại không thể về trạng thái cơ bản bằng một photon, theo đúng những quy tắc của Q2 đã giữ mức $6^3P_0$ của thuỷ ngân. Nguyên tử ở một trong hai mức đó giữ năng lượng cho tới khi một va chạm lấy nó đi.

Các photon tử ngoại hầu như không thoát khỏi chất khí. Chẳng bao lâu một nguyên tử neon khác ở trạng thái cơ bản hấp thụ photon $\qty{73.59}{nm}$, vì photon khớp đúng bậc năng lượng của nó. Rồi nguyên tử ấy phát ra một photon mới theo một hướng ngẫu nhiên. Ánh sáng chuyền từ nguyên tử này sang nguyên tử khác và rời chất khí một cách chậm chạp. Ánh sáng mà một chất phát ra ngay sau khi hấp thụ ánh sáng được gọi là **huỳnh quang**. Lớp phủ của đèn huỳnh quang cũng làm như vậy, nhưng đổi màu ánh sáng. Nó hấp thụ vạch tử ngoại của thuỷ ngân và phát ra ánh sáng nhìn thấy. Huỳnh quang tắt gần như ngay khi ánh sáng kích thích nó tắt, @fig:frh-fluor-phos (a).

## Ống Franck-Hertz chứa neon

Ống neon dùng trong trường học chứa khí ở áp suất khoảng $\qty{10}{hPa}$ tại nhiệt độ phòng [@lddidactic2013]. Electron rời một catôt nung nóng, đi qua lưới thứ nhất điều khiển dòng điện, rồi được tăng tốc về phía lưới thứ hai. Điện áp tăng tốc $V_\mathrm{a}$ lên tới $\qty{80}{V}$, và một điện áp hãm nhỏ ngăn các electron chậm tới cực góp, như với thuỷ ngân. Dòng điện có các cực đại cách nhau khoảng $\qty{19}{V}$. Hai đường cong trong tờ hướng dẫn của nhà sản xuất cho các khoảng cách $\qty{18.5}{V}$ và $\qty{18.2}{V}$, ứng với hai cách đặt điện áp điều khiển và điện áp hãm.

::: experiment xp:frh-neon (Đường cong dòng điện và ánh sáng của ống neon)
Một ống neon ở khoảng $\qty{10}{hPa}$ và nhiệt độ phòng có điện áp tăng tốc lên tới $\qty{80}{V}$. Các cực đại dòng điện cách nhau $\qty{18.5}{V}$ trong một lần đo và $\qty{18.2}{V}$ trong lần khác. Giữa hai lưới hiện ra các lớp sáng đỏ và vàng, cứ tăng thêm khoảng $\qty{19}{V}$ thì thêm một lớp. Có một lớp ở $\qty{30}{V}$, hai lớp ở $\qty{48}{V}$ và ba lớp ở $\qty{68}{V}$ [@lddidactic2013].
:::

Các khoảng cách nằm gần nhóm 3p, từ 18,38 đến $\qty{18.97}{eV}$, và cao hơn hẳn nhóm 3s. Vậy va chạm trong neon chủ yếu đưa nguyên tử lên các mức 3p, ít khi lên các mức 3s. Cấu trúc phụ mờ bên cạnh mỗi cực đại đến từ các mức 3s, mà va chạm đạt tới sớm hơn khoảng $\qty{2}{eV}$ [@lddidactic2013]. Khoảng cách $\qty{18.2}{V}$ nằm hơi thấp hơn mức 3p thấp nhất. Va chạm với các mức 3s kéo năng lượng mất trung bình xuống, và các cực đại của neon khá rộng. Vậy các đường cong cho biết nhóm mức, chứ không phải một mức riêng.

## Các lớp sáng

Trong neon, ánh sáng cho thấy va chạm xảy ra ở đâu. Nguyên tử được nâng lên một mức 3p sẽ rơi xuống 3s trong vòng vài chục nanô giây. Vì thế ánh sáng màu cam đánh dấu những chỗ electron đạt khoảng $\qty{19}{eV}$. Gần cực đại thứ nhất, electron chỉ đạt năng lượng ấy ở sát lưới thứ hai, và một lớp mỏng phát sáng ở đó. Khi $V_\mathrm{a}$ tăng, electron đạt năng lượng ấy sớm hơn, và lớp sáng dời dần về phía catôt, @fig:frh-neon-bands (a). Sau va chạm đầu tiên, electron bắt đầu lại gần như từ trạng thái nghỉ và tích năng lượng từ đầu. Khi $V_\mathrm{a}$ tăng thêm chừng một khoảng cách nữa, electron đạt $\qty{19}{eV}$ lần thứ hai trước khi tới lưới, và một lớp sáng thứ hai xuất hiện. Mỗi lớp sáng là cùng một bậc như một cực đại của dòng điện, nhưng nhìn thấy bằng ánh sáng.

::: figure fig:frh-neon-bands {fig=q1-09-neon-bands width=1}
(a) Các lớp sáng giữa hai lưới trong một mô hình đơn giản, ở ba điện áp tăng tốc. Điện trường giữa hai lưới được coi là đều, và vị trí các lớp suy ra từ đường thẳng ở (b). (b) Điện áp tại đó thấy $k$ lớp sáng, theo tờ hướng dẫn của LD Didactic [@lddidactic2013], cùng đường thẳng bình phương tối thiểu. Đường nét đứt ở $\qty{80}{V}$ cắt nó tại $k = 3{,}65$.
:::

::: example ex:frh-neon-layers (Bao nhiêu lớp sáng ở 80 V?)
Tờ hướng dẫn thấy một lớp sáng ở $\qty{30}{V}$, hai lớp ở $\qty{48}{V}$ và ba lớp ở $\qty{68}{V}$. Hãy khớp một đường thẳng qua các điểm này và tìm số lớp sáng ở $\qty{80}{V}$, giới hạn trên của nguồn.

Viết điện áp tại đó thấy $k$ lớp sáng là $V_k = V_0 + k\,\Delta V$. Giá trị trung bình của $k$ là 2, còn điện áp trung bình là $\qty{48.667}{V}$. Hệ số góc bình phương tối thiểu là $\Delta V = [(-1)(30 - 48{,}667) + (1)(68 - 48{,}667)]\ \mathrm{V}/2 = \qty{19.00}{V}$, và tung độ gốc là $V_0 = (48{,}667 - 2 \times 19{,}00)\ \mathrm{V} = \qty{10.67}{V}$. Ở $\qty{80}{V}$, đường thẳng cho $k = (80 - 10{,}67)/19{,}00 = 3{,}65$, nên có ba lớp sáng, còn lớp thứ tư cần $(10{,}67 + 4 \times 19{,}00)\ \mathrm{V} = \qty{86.67}{V}$.
:::

Hệ số góc $\qty{19.0}{V}$ khớp với khoảng cách giữa các cực đại dòng điện và với nhóm 3p. Tung độ gốc $\qty{10.67}{V}$ không phải là một năng lượng của neon. Nó chứa hiệu điện thế tiếp xúc của các điện cực. Nó còn chứa một thực tế khác: lớp sáng mới hình thành rất mờ, nên chỉ thấy được sau khi điện áp tăng thêm vài vôn. Giống như độ dịch $V_\mathrm{c}$ của thuỷ ngân, nó không ảnh hưởng tới hệ số góc. Ba điểm không cho một độ bất định đáng nêu: chúng nằm cách đường thẳng không quá $\qty{0.7}{V}$, và mỗi số đọc là một ước đoán của mắt.

::: check chk:frh-neon
1. Một electron $\qty{17.5}{eV}$ va vào một nguyên tử neon ở trạng thái cơ bản. Nó có thể kích thích nhóm mức nào, và giữ lại ít nhất bao nhiêu động năng?
2. Vạch $\qty{640.22}{nm}$ trong không khí kết thúc ở mức 3s tại $\qty{16.6191}{eV}$. Lấy chiết suất của không khí là 1,00028. Vạch này xuất phát từ mức nào?
3. Vì sao ống neon phát sáng giữa hai lưới, còn ống thuỷ ngân ở $\qty{180}{°C}$ hầu như không có ánh sáng ở đó?
:::
