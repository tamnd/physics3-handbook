---
title: Nhiệt độ đo cái gì
source: content/T1-thermal-physics/01-temperature/06-tem-molecules.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Từ năm 2019, kelvin dựa trên hằng số Boltzmann, và @sec:tem-absolute-zero đã nói rằng một kelvin làm năng lượng nhiệt $k_\mathrm{B}T$ thay đổi một lượng bằng giá trị của $k_\mathrm{B}$ tính theo jun. Mục này nói năng lượng đó là gì. Nó phát biểu mối liên hệ giữa nhiệt độ của một chất khí và chuyển động của các phân tử của nó, mà Chương 2 rút ra, và đặt các nhiệt độ của tự nhiên lên cùng một thang. Mục này kết thúc với hai điều mà nhiệt độ không phải là.

## Chuyển động của các phân tử

Không khí trong một căn phòng là một đám đông phân tử, khoảng $2{,}5 \times 10^{25}$ phân tử trong mỗi mét khối ở \qty{20}{°C}. Chúng bay theo mọi hướng với tốc độ khoảng \qty{500}{m/s}, nhanh hơn âm thanh, và mỗi phân tử va chạm với một phân tử khác vài tỉ lần mỗi giây. Áp suất lên một đồng hồ đo là lực đẩy của các va chạm đó lên bề mặt của nó. Chương 2 tính lực đẩy đó từ chuyển động của các phân tử, so sánh nó với nhiệt kế khí của @sec:tem-gas-thermometer, và tìm ra mối liên hệ giữa hai bên:
$$ \text{động năng trung bình của một phân tử} = \tfrac32\,k_\mathrm{B} T . $$ {#eq:tem-mean-energy}
Năng lượng ở đây là năng lượng của chuyển động của mỗi phân tử từ chỗ này sang chỗ khác, lấy trung bình trên mọi phân tử của chất khí. Quy tắc này đúng với mọi chất khí ở áp suất thấp, dù các phân tử của nó là gì. Một phân tử cacbon điôxit nặng gấp 11 lần một phân tử heli và chuyển động chậm hơn, nhưng trong cùng một phòng hai phân tử có cùng động năng trung bình.

Vậy nhiệt độ của một chất khí đo năng lượng trung bình của chuyển động hỗn loạn của các phân tử của nó, và $k_\mathrm{B}$ đổi kelvin ra jun. Đó là lí do kelvin năm 2019 có thể dựa trên $k_\mathrm{B}$: ấn định giá trị của nó là nói một kelvin bằng bao nhiêu jun năng lượng nhiệt. Tích $k_\mathrm{B}T$ được gọi là năng lượng nhiệt ở nhiệt độ $T$. Nó là đơn vị năng lượng tự nhiên ở nhiệt độ đó, và phần còn lại của cuốn sách này so sánh các năng lượng với nó.

::: example ex:tem-thermal-energy (Năng lượng nhiệt ở nhiệt độ phòng)
Tìm $k_\mathrm{B}T$ ở \qty{20}{°C} theo jun và theo electronvôn, và động năng trung bình của một phân tử không khí.

*Nhiệt độ.* Theo @eq:tem-celsius, $T = 20 + 273{,}15 = \qty{293.15}{K}$.

*Giải.* Với $k_\mathrm{B} = \const{k_B}$,
$$ k_\mathrm{B}T = \qty{1.380649e-23}{J/K} \times \qty{293.15}{K} = \qty{4.047e-21}{J} . $$
Một electronvôn bằng \qty{1.602177e-19}{J}, nên $k_\mathrm{B}T = \qty{0.02526}{eV}$, khoảng $\tfrac{1}{40}$ eV. Theo @eq:tem-mean-energy, một phân tử không khí có động năng trung bình $1{,}5 \times \qty{4.047e-21}{J} = \qty{6.07e-21}{J}$, tức là \qty{0.0379}{eV}.

*Kiểm tra.* Một mol chứa $N_\mathrm{A} = \const{N_A}$ phân tử, và $N_\mathrm{A} k_\mathrm{B}$ là hằng số khí mol $R = \const{R}$. Vậy một mol có $N_\mathrm{A} k_\mathrm{B} T = RT = \qty{2437}{J}$, và $\qty{2437}{J} / (6{,}022 \times 10^{23}) = \qty{4.047e-21}{J}$.
:::

Một phần bốn mươi electronvôn là nhỏ so với các năng lượng của hóa học. Hai nguyên tử của một phân tử ôxi liên kết với nhau bằng khoảng \qty{5.1}{eV}, gấp hai trăm lần $k_\mathrm{B}T$ ở nhiệt độ phòng, nên các va chạm trong không khí của một căn phòng gần như không bao giờ phá vỡ nó. Một phản ứng có một bước cần vài chục $k_\mathrm{B}T$ thì chậm ở nhiệt độ phòng và nhanh trong ngọn lửa. Chương 14 làm cho phép so sánh này chính xác.

## Các nhiệt độ của tự nhiên

Các nhiệt độ mà vật lí gặp trải trên 17 bậc của mười. Trên một thang có các bước bằng nhau, khí lạnh nhất của một phòng thí nghiệm và lõi Mặt Trời không thể nằm chung một trang, nên @fig:tem-ladder đặt chúng trên một thang lôgarit, với $k_\mathrm{B}T$ tính theo electronvôn trên trục phía trên.

::: figure fig:tem-ladder {fig=t1-01-ladder width=1}
Các nhiệt độ của tự nhiên trên một thang lôgarit, từ một khí nguyên tử natri được làm lạnh đến \qty{0.45}{nK} năm 2003 [@leanhardt2003] đến lõi Mặt Trời ở \qty{1.57e7}{K} [@williams2024sun]. Ngưng tụ Bose-Einstein đầu tiên, của các nguyên tử rubiđi, ở \qty{170}{nK} [@anderson1995]; bức xạ phông vi sóng vũ trụ ở \qty{2.725}{K} [@fixsen2009] và bề mặt Mặt Trời ở \qty{5772}{K} [@prsa2016]. Trục phía trên cho năng lượng nhiệt $k_\mathrm{B}T$ tính theo electronvôn.
:::

Sự sống, thời tiết và phần lớn cuốn sách này nằm trong một dải hẹp của thang này, từ khoảng 200 đến \qty{400}{K}, nơi nước có thể là chất lỏng và $k_\mathrm{B}T$ bằng vài phần trăm electronvôn. Dưới dải đó, các chất khí lần lượt ngưng tụ: nitơ ở \qty{77}{K}, heli ở \qty{4.2}{K}. Các phòng thí nghiệm đạt đến milikelvin bằng một máy làm lạnh pha loãng và đạt đến nanôkelvin bằng laser và bẫy từ, và ở đó vật lí lượng tử chi phối chuyển động. Trên dải đó, sắt nóng chảy ở \qty{1811}{K}, và ở bề mặt Mặt Trời $k_\mathrm{B}T$ bằng nửa electronvôn. Trong lõi Mặt Trời nó bằng \qty{1.35}{keV}, đủ để các hạt nhân hiđrô đến gần nhau và hợp hạch.

## Nhiệt độ không phải là gì

Nhiệt độ không phải là năng lượng của một phân tử. Tại mỗi thời điểm, năng lượng của các phân tử của một chất khí trải rộng: một số có năng lượng gấp vài lần giá trị trung bình, một ít gần như không có năng lượng, và mỗi phân tử thay đổi năng lượng của nó sau mỗi va chạm. Quy tắc của @eq:tem-mean-energy nói về giá trị trung bình trên cả đám đông, và nhiệt độ là một tính chất của đám đông ở trạng thái cân bằng, theo nghĩa của @sec:tem-zeroth-law. Chương 14 tìm hình dạng của sự phân bố đó, và $k_\mathrm{B}T$ quyết định độ rộng của nó. Một phân tử riêng lẻ có một năng lượng, nhưng không có nhiệt độ.

Nhiệt độ cũng không phải là tốc độ của một vật. Năng lượng trong @eq:tem-mean-energy là năng lượng của chuyển động hỗn loạn của các phân tử, đo so với chuyển động chung của chúng. Không khí trong khoang của một máy bay bay với tốc độ \qty{250}{m/s} chuyển động cùng máy bay, và một nhiệt kế trong khoang chỉ cùng số đọc như trên mặt đất. Nếu chuyển động chung được tính, mỗi phân tử nitơ, có khối lượng \qty{4.65e-26}{kg}, sẽ có thêm $\tfrac12 \times \qty{4.65e-26}{kg} \times (\qty{250}{m/s})^2 = \qty{1.45e-21}{J}$ động năng. Theo @eq:tem-mean-energy, đó là năng lượng của \qty{70}{K}, và không khí trong khoang sẽ ở khoảng \qty{90}{°C}. Một quả bóng đang bay không ấm hơn một quả bóng đứng yên (@fig:tem-not-speed).

::: figure fig:tem-not-speed {fig=t1-01-not-speed width=1}
Vận tốc của vài phân tử của một chất khí trong một cái hộp. (a) Hộp đứng yên: các vận tốc hướng theo mọi phía, và trung bình của chúng bằng không. (b) Cùng cái hộp đó chuyển động sang phải: mỗi phân tử có cùng vận tốc hỗn loạn như trong (a) cộng với vận tốc chung của hộp (mũi tên màu xám). Các phần hỗn loạn, và do đó nhiệt độ, như nhau trong cả hai trường hợp.
:::

::: check chk:tem-molecules
1. Tìm $k_\mathrm{B}T$ theo electronvôn ở điểm sôi của nitơ, \qty{77}{K}, và ở bề mặt Mặt Trời, \qty{5772}{K}.
2. Theo @eq:tem-mean-energy, động năng trung bình của một phân tử không khí tăng bao nhiêu lần từ \qty{0}{°C} đến \qty{100}{°C}?
3. Một phân tử heli và một phân tử cacbon điôxit ở trong cùng một phòng. Phân tử nào có động năng trung bình lớn hơn? Phân tử nào chuyển động nhanh hơn?
4. Một đoàn tàu chạy với tốc độ \qty{80}{m/s}. Không khí trong các toa của nó có ấm hơn không khí ở nhà ga không, nếu các điều kiện khác như nhau? Vì sao?
:::
