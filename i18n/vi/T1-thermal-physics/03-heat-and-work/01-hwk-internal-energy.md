---
title: Nội năng
source: content/T1-thermal-physics/03-heat-and-work/01-hwk-internal-energy.md
source_hash: "54683b75"
translator: agent
reviewed_by: ""
---

Một cốc trà nóng nằm yên trên bàn. Nó không có vận tốc, nên theo ngôn ngữ của M1, động năng bằng không. Nó vẫn ở độ cao của mặt bàn, nên thế năng không đổi. Vậy mà nó sưởi ấm tay bạn, và có thể làm tan một viên đá. Năng lượng làm việc đó nằm ở đâu? Nó nằm bên trong trà, trong chuyển động của các phân tử.

## Năng lượng bên trong một vật

Trong M1, một vật có động năng khi cả vật chuyển động, và có thế năng do vị trí của nó trong một trường. Bên trong vật, các phân tử cũng chuyển động. Trong chất khí, chúng bay từ thành này sang thành kia. Trong chất lỏng, chúng trượt qua nhau, còn trong chất rắn, chúng rung quanh những vị trí cố định. Các phân tử gồm hai nguyên tử trở lên còn quay và dao động. Giữa các phân tử có lực tác dụng, và các lực đó cho một thế năng liên kết.

::: definition def:hwk-internal-energy (Nội năng)
**Nội năng** $U$ của một hệ là năng lượng của các phân tử trong hệ, xét trong hệ quy chiếu mà cả hệ đứng yên. Đó là động năng của chuyển động của chúng: chuyển động từ chỗ này sang chỗ khác, chuyển động quay và dao động. Cộng thêm vào đó là thế năng của các lực giữa chúng.
:::

Vậy năng lượng toàn phần của một vật là động năng của cả vật, cộng thế năng, cộng $U$. Một quả bóng bay ngang phòng có đủ cả ba. Vật lí nhiệt nghiên cứu phần thứ ba, nên ta xét các hệ đứng yên, không đổi độ cao, và chỉ theo dõi $U$. Bên trong các phân tử còn có thêm năng lượng, trong các electron, các hạt nhân và các liên kết hóa học. Ta không tính phần này vào $U$ cho tới khi có một quá trình làm nó thay đổi, như sự cháy. @fig:hwk-molecules cho thấy $U$ gồm những gì trong một chất khí và trong một chất rắn.

::: figure fig:hwk-molecules {fig=t1-03-molecules width=1}
Nội năng gồm những gì. (a) Các nguyên tử heli bay từ chỗ này sang chỗ khác, và $U$ là động năng của chúng. (b) Các phân tử nitơ vừa bay vừa quay. (c) Các nguyên tử của một chất rắn rung quanh vị trí của chúng, và các liên kết giữa chúng, vẽ như những lò xo, tích thế năng khi bị kéo giãn.
:::

## Nội năng của khí lí tưởng

Với một loại hệ, ta đã tính được $U$. Vì sao khí lí tưởng là trường hợp dễ? Trong khí lí tưởng đơn nguyên tử, như heli hay agon, mỗi phân tử là một nguyên tử. Chúng không quay hay dao động theo cách nào tích năng lượng, và không tác dụng lực lên nhau giữa các va chạm. Vậy $U$ là động năng của các nguyên tử khi chúng chuyển động từ chỗ này sang chỗ khác, và không gì hơn. @sec:gas-kinetic-temperature đã tìm ra giá trị trung bình của nó cho một nguyên tử, $\tfrac32 k_\mathrm{B} T$ (@eq:gas-mean-energy). Với $N$ nguyên tử, tức $n$ mol,
$$ U = \tfrac32 N k_\mathrm{B} T = \tfrac32 nRT . $$ {#eq:hwk-u-monatomic}

Nội năng của một lượng khí lí tưởng cho trước chỉ phụ thuộc vào nhiệt độ. Nén khí xuống còn nửa thể tích ở cùng nhiệt độ, $U$ vẫn giữ nguyên. Tăng gấp đôi nhiệt độ kelvin, từ 300 lên \qty{600}{K}, $U$ tăng gấp đôi. Theo định luật khí lí tưởng, $nRT = pV$, nên ta cũng có thể viết $U = \tfrac32 pV$.

Các phân tử nitơ và ôxi, hai thành phần chính của không khí, mỗi phân tử có hai nguyên tử. Gần nhiệt độ phòng, chúng vừa bay vừa quay, và chuyển động quay cũng tích năng lượng. Với một chất khí như vậy,
$$ U = \tfrac52 nRT . $$ {#eq:hwk-u-diatomic}
Chương 4 giải thích hệ số $\tfrac52$ từ đâu mà ra. Ở đây $U$ vẫn tỉ lệ với $T$, với một hệ số lớn hơn (@fig:hwk-u-gases). Với chất lỏng và chất rắn thì không có công thức đơn giản, vì lực giữa các phân tử có vai trò. Chương 4 đo nội năng của chúng bằng cách nung nóng.

::: figure fig:hwk-u-gases {fig=t1-03-u-gases width=0.8}
Nội năng của một mol heli, $\tfrac32 RT$, và của một mol không khí, $\tfrac52 RT$, theo nhiệt độ kelvin. Cả hai là những đường thẳng đi qua gốc tọa độ. Ở \qty{300}{K}, chúng đạt \qty{3.74}{kJ} và \qty{6.24}{kJ}.
:::

::: example ex:hwk-balloon (Năng lượng trong một quả bóng heli)
Một quả bóng bay chứa \qty{10}{L} heli ở \qty{20}{°C} và \qty{101.3}{kPa}. Tìm nội năng của khí.

*Giải.* Heli là khí đơn nguyên tử, nên theo @eq:hwk-u-monatomic và định luật khí lí tưởng
$$ U = \tfrac32 pV = 1.5 \times \qty{101300}{Pa} \times \qty{0.010}{m^3} = \qty{1520}{J} . $$

*Kiểm tra.* Lượng khí là $n = pV/RT = 1013/(8{,}314 \times 293{,}15) = \qty{0.416}{mol}$, và $\tfrac32 nRT$ cho đúng \qty{1520}{J}. Đó là công để nâng một khối lượng \qty{1}{kg} lên cao \qty{155}{m}, chứa trong một quả bóng nặng vài gam.
:::

## Một hàm trạng thái

Hãy nhìn lại một cốc trà ở \qty{25}{°C}. Nó đạt nhiệt độ đó nhờ ấm đun, hay nhờ được khuấy rất lâu? Không phép thử nào trên trà trả lời được. Các phân tử trà chuyển động như nhau trong cả hai trường hợp, nên nội năng cũng như nhau. Đó là câu trả lời cho câu hỏi của @fig:hwk-predict: hai cốc kết thúc ở cùng một trạng thái, với cùng một năng lượng.

Trạng thái của một lượng khí cố định được cho bởi áp suất, thể tích và nhiệt độ. Hai trong ba đại lượng này xác định đại lượng thứ ba, theo định luật khí lí tưởng. Nội năng không phụ thuộc vào gì khác ngoài trạng thái.

::: definition def:hwk-function-of-state (Hàm trạng thái)
**Hàm trạng thái** là một đại lượng có một giá trị duy nhất ở mỗi trạng thái của một hệ, bất kể trước đó hệ đã trải qua những gì.
:::

Nhiệt độ, áp suất, thể tích và nội năng đều là hàm trạng thái. Vậy khi một hệ đi từ trạng thái 1 sang trạng thái 2, độ biến thiên $\Delta U = U_2 - U_1$ là như nhau theo mọi đường đi giữa hai trạng thái. Hãy nghĩ tới một chuyến đi bộ qua đồi. Độ cao của bạn so với mặt biển chỉ phụ thuộc vào chỗ bạn đứng. Quãng đường bạn đi để tới đó lại phụ thuộc vào lối đi bạn chọn. Nội năng giống như độ cao. @sec:hwk-heat-and-work cho thấy nhiệt và công giống như quãng đường.

::: example ex:hwk-room (Không khí trong một căn phòng, trước và sau khi sưởi)
@exr:gas-room-energy đã xét không khí trong một căn phòng \qty{50}{m^3} ở \qty{101.3}{kPa}. Một lò sưởi làm nó ấm từ 15 lên \qty{22}{°C}. Phòng không kín hơi, nên không khí rò ra ngoài và áp suất giữ nguyên. Tìm nội năng của không khí trong phòng trước và sau khi sưởi. Coi không khí là khí lí tưởng lưỡng nguyên tử.

*Giải.* Theo @eq:hwk-u-diatomic và định luật khí lí tưởng, $U = \tfrac52 nRT = \tfrac52 pV$. Áp suất và thể tích của phòng trước và sau như nhau, nên
$$ U = 2.5 \times \qty{101300}{Pa} \times \qty{50}{m^3} = \qty{12.7}{MJ} $$
ở cả hai lúc. Việc sưởi không làm thay đổi nội năng của không khí trong phòng.

*Kiểm tra.* Lúc trước, phòng chứa $n = pV/RT = \qty{2114}{mol}$ ở \qty{288.15}{K}. Lúc sau, phòng chứa \qty{2064}{mol} ở \qty{295.15}{K}. Mỗi phân tử có năng lượng lớn hơn 2,4 %, và 2,4 % số phân tử đã ra ngoài. Vậy năng lượng của lò sưởi đã đi đâu? Nó đi vào tường và đồ đạc, và ra ngoài cùng với không khí bị rò.
:::

::: check chk:hwk-internal-energy
1. Tìm nội năng của \qty{2.0}{mol} agon ở \qty{400}{K}.
2. Một khí lí tưởng đơn nguyên tử bị nén còn nửa thể tích, và áp suất tăng gấp đôi. Nội năng của khí có thay đổi không?
3. Tìm nội năng của \qty{1.0}{mol} nitơ ở \qty{300}{K}. Nội năng tăng thêm bao nhiêu khi khí ấm lên tới \qty{310}{K}?
4. Xét một chất khí trong một xilanh. Trong các đại lượng sau, đại lượng nào là hàm trạng thái: nhiệt độ của khí, công thực hiện lên khí trong một giờ vừa qua, thể tích của khí, nội năng của khí?
:::
