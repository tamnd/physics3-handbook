---
title: Đọc phổ
source: content/M2-oscillations-and-waves/09-fourier-analysis/05-fou-spectra.md
source_hash: "b05df169"
translator: agent:e1ch03
reviewed_by: ""
---

Một giọng nói, một tiếng huýt sáo, một dây đàn guitar và một tháng thủy triều dường như chẳng có mấy điểm chung. Nhưng mỗi thứ đều cho một bản ghi gồm các con số, và bản ghi nào cũng có phổ. Mục này đọc bốn phổ đó. Mỗi phổ cho thấy một khía cạnh khác của cùng một phần toán học.

## Giọng nói: một nguồn và một bộ lọc {#sec:fou-voice}

Một âm hữu thanh bắt đầu ở [dây thanh]{.idx} trong thanh quản. Không khí từ phổi đẩy chúng tách ra, chúng đóng sập lại, và chu trình lặp lại khoảng 100 đến 150 lần mỗi giây ở nam giới và khoảng gấp đôi ở nữ giới. Dòng không khí đi qua dây thanh là một chuỗi xung với chu kì $T$. Theo @sec:fou-pulse-train, phổ của nó là một tập hợp các vạch tại các họa âm $nf_1$ của độ cao $f_1 = 1/T$, với độ lớn giảm chậm. Đây là [nguồn]{.idx key="mô hình nguồn-bộ lọc"}. Không khí trong họng và miệng, dài khoảng $\qty{17}{cm}$ từ dây thanh đến môi, là một ống có các cộng hưởng, như các ống của Chương 8 (@sec:stw-tube-ends). Nó cho một số tần số đi qua nhiều hơn các tần số khác. Đây là bộ lọc. Âm thanh rời khỏi môi có các vạch của nguồn, mỗi vạch được nhân với độ lợi của bộ lọc tại tần số của nó [@fant1960].

::: definition def:fou-formant (Formant)
**Formant** là một cộng hưởng của ống phát âm, được thấy như một đỉnh rộng trong đường bao của phổ của một nguyên âm. Các formant được đánh số từ thấp nhất, $F_1$, $F_2$, $F_3$. Chúng do hình dạng của lưỡi, hàm và môi quyết định, không do độ cao quyết định.
:::

@fig:fou-source-filter dựng nguyên âm /a/ theo cách này, với độ cao $\qty{120}{Hz}$ và các formant mà [Peterson]{.idx key="Peterson, Gordon E."} và [Barney]{.idx key="Barney, Harold L."} đã đo ở nam giới: $\qty{730}{Hz}$, $\qty{1090}{Hz}$ và $\qty{2440}{Hz}$ [@peterson1952]. Các vạch luôn cách nhau $\qty{120}{Hz}$. Các formant quyết định vạch nào mạnh. Một formant không phải là một họa âm: nó là một tính chất của ống, và nó đứng yên tại chỗ khi độ cao thay đổi và các vạch trượt bên dưới nó.

::: figure fig:fou-source-filter {fig=m2-09-source-filter width=1}
Mô hình của nguyên âm /a/ ở độ cao $\qty{120}{Hz}$, tính bằng decibel. (a) Nguồn: các họa âm giảm theo $1/n$. (b) Bộ lọc: độ lợi của ống phát âm, với ba formant. (c) Âm thanh: mỗi họa âm của (a) nhân với độ lợi của (b) tại tần số của nó, với độ lợi vẽ nét đứt. Hãy tìm các họa âm nằm gần ba cái bướu nhất.
:::

Đổi [nguyên âm]{.idx} thì các formant dịch chuyển. Với /i/ (như trong "heed"), lưỡi nâng cao và đưa ra trước, làm cho khoang phía trước nhỏ: $F_1 = \qty{270}{Hz}$, $F_2 = \qty{2290}{Hz}$. Với /u/ (như trong "who'd"), môi tròn lại và ống dài: $F_1 = \qty{300}{Hz}$, $F_2 = \qty{870}{Hz}$. @fig:fou-vowels (a) cho thấy phổ của hai nguyên âm ở cùng một độ cao, và (b) cho thấy hai formant đầu tiên của mười nguyên âm tiếng Anh. Mỗi nguyên âm có vị trí riêng trong mặt phẳng $F_1$ và $F_2$, và vị trí đó là thứ mà tai dùng để phân biệt các nguyên âm. Đây là lời đáp cho câu hỏi mở đầu chương: một nguyên âm là một tập hợp các họa âm của độ cao, với cường độ do hai hoặc ba formant quyết định.

::: figure fig:fou-vowels {fig=m2-09-vowels width=1}
(a) Phổ của các nguyên âm mô hình /i/ và /u/ ở độ cao $\qty{120}{Hz}$, tính bằng decibel, với độ lợi của ống phát âm vẽ nét đứt. (b) Hai formant đầu tiên của mười nguyên âm tiếng Anh, là các giá trị trung bình cho nam giới của Peterson và Barney, mỗi nguyên âm được gọi theo từ chứa nó [@peterson1952]. Hãy tìm /a/ (hod), /i/ (heed) và /u/ (who'd) trong (b).
:::

::: example ex:fou-pitch (Độ cao từ khoảng cách giữa các họa âm)
Phổ của một nguyên âm được hát cho thấy các đỉnh mạnh ở $\qty{362}{Hz}$, $\qty{482}{Hz}$, $\qty{602}{Hz}$, $\qty{722}{Hz}$ và $\qty{842}{Hz}$, và chỉ một đỉnh yếu gần $\qty{120}{Hz}$. Độ cao là bao nhiêu?

Độ cao không phải là tần số của đỉnh cao nhất. Các đỉnh là họa âm của cùng một độ cao, nên chúng cách nhau $f_1$, và ước lượng tốt nhất dùng khoảng cách rộng nhất: $(\qty{842}{Hz} - \qty{362}{Hz})/4 = \qty{120.0}{Hz}$. Kiểm tra: $\qty{362}{Hz}/3 = \qty{120.7}{Hz}$ và $\qty{842}{Hz}/7 = \qty{120.3}{Hz}$, nên các đỉnh là các họa âm 3 đến 7, và độ cao là $f_1 = \qty{120}{Hz}$. Mỗi lần đọc một đỉnh có độ bất định khoảng bằng độ rộng ô, và chia một khoảng cách của bốn họa âm cho 4 cũng chia độ bất định này cho 4. Tai tìm ra cùng [độ cao]{.idx key="độ cao (của âm)!thiếu âm cơ bản"} đó từ khoảng cách. Một đường dây điện thoại loại bỏ mọi thứ dưới khoảng $\qty{300}{Hz}$, và do đó loại bỏ cả âm cơ bản của giọng hầu hết nam giới, vậy mà độ cao vẫn được nghe ở $\qty{120}{Hz}$.
:::

## Một tiếng huýt sáo và một cây guitar {#sec:fou-whistle-guitar}

Một tiếng huýt sáo gần với một âm đơn. Không khí trong miệng là một bộ cộng hưởng duy nhất, không có họa âm nào khớp với nó, nên phổ của nó là một vạch, như trong @fig:fou-whistle-guitar (a). Một dây đàn guitar thì ngược lại. Lực của dây lên ngựa đàn theo độ dốc của dây ở đầu dây. Với dây lí tưởng của Chương 8, được gảy tại một phần năm chiều dài, độ dốc đó chuyển qua lại giữa hai giá trị: nó là một chuỗi xung chữ nhật, ở mức cao trong một phần năm của mỗi chu kì. Theo @eq:fou-rect, các họa âm của nó có độ lớn $\lvert\sin(n\pi/5)\rvert/n$, và các họa âm 5, 10 và 15 vắng mặt, như @sec:stw-pluck-point đã tìm ra từ các mode. @fig:fou-whistle-guitar (b) cho thấy sóng và các vạch của nó.

::: figure fig:fou-whistle-guitar {fig=m2-09-whistle-guitar width=1}
Hai âm thanh và phổ của chúng tính bằng decibel. (a) Một tiếng huýt sáo ở $\qty{1}{kHz}$: một vạch. (b) Lực lên ngựa đàn của một dây guitar lí tưởng ở $\qty{110}{Hz}$, được gảy tại một phần năm chiều dài: các vạch ở mọi bội số của $\qty{110}{Hz}$, với các vạch vắng mặt được đánh dấu bằng các vòng tròn rỗng. Hãy so sánh hình dạng của mỗi sóng với số vạch của nó.
:::

## Phổ đồ {#sec:fou-spectrogram}

Phổ của cả một bản ghi âm cho biết những tần số nào có trong đó, nhưng không cho biết khi nào. Một giai điệu và cùng các nốt đó chơi cùng một lúc sẽ cho cùng các vạch. Cách giải quyết là cắt bản ghi âm thành những đoạn ngắn và lấy phổ của từng đoạn.

::: definition def:fou-spectrogram (Phổ đồ)
**Phổ đồ** là một hình ảnh của phổ của các cửa sổ ngắn của một tín hiệu, nối tiếp nhau: thời gian theo chiều ngang, tần số theo chiều đứng, và cường độ của mỗi tần số trong mỗi cửa sổ thể hiện bằng độ đậm nhạt.
:::

Độ dài của cửa sổ là một lựa chọn, và @sec:fou-uncertainty nói rằng đó là một sự đánh đổi. Một cửa sổ ngắn xác định tốt thời điểm của một âm nhưng xác định kém tần số của nó; một cửa sổ dài thì ngược lại. @fig:fou-spectrogram-whistle cho thấy một giây của một tiếng huýt sáo cao dần với một chút vibrato, cộng với hai tiếng tách, với các cửa sổ $\qty{4}{ms}$ và $\qty{64}{ms}$. Cửa sổ $\qty{4}{ms}$ có các ô cách nhau $\qty{250}{Hz}$; nó cho thấy mỗi tiếng tách là một vạch mảnh, và tiếng huýt sáo là một dải rộng. Cửa sổ $\qty{64}{ms}$ có các ô cách nhau $\qty{15.6}{Hz}$; nó cho thấy tiếng huýt sáo là một vạch mảnh lượn lên xuống, và nó làm nhòe mỗi tiếng tách ra trên độ dài của cửa sổ. Phổ đồ của @fig:fou-opening dùng các cửa sổ $\qty{32}{ms}$, đủ dài để tách các họa âm cách nhau $\qty{100}{Hz}$ và đủ ngắn để theo kịp sự chuyển từ nguyên âm này sang nguyên âm tiếp theo.

::: figure fig:fou-spectrogram-whistle {fig=m2-09-spectrogram-whistle width=1}
Phổ đồ của một giây của một tiếng huýt sáo mô hình cao dần từ 1 đến $\qty{2}{kHz}$ với vibrato, và hai tiếng tách, với các cửa sổ Hann (a) $\qty{4}{ms}$ và (b) $\qty{64}{ms}$. Chỗ đậm hơn là chỗ âm mạnh hơn. Hãy so sánh độ sắc nét của các tiếng tách và của tiếng huýt sáo trong mỗi hình.
:::

## Thủy triều ở Boston {#sec:fou-tides}

Một trạm đo thủy triều là một micro chậm. @fig:fou-tide-spectrum (a) cho thấy mực nước biển theo từng giờ ở Boston trong tháng 1 năm 2025, bản ghi của Chương 13 của M1 (@fig:tide-gauge-record) [@noaa2026], và (b) cho thấy phổ biên độ của nó từ chương trình của @sim:fou-fourier. Phổ Hann có ba đỉnh rõ. Đỉnh cao nhất ở $\qty{1.932}{d^{-1}}$, ứng với chu kì $\qty{12.42}{h}$, với biên độ $\qty{1.335}{m}$: [thủy triều Mặt Trăng]{.idx key="thủy triều!Mặt Trăng, M2"} M2. Gần một chu kì mỗi ngày có hai đỉnh nhỏ, ở $\qty{0.934}{d^{-1}}$ với $\qty{0.132}{m}$ và ở $\qty{1.000}{d^{-1}}$ với $\qty{0.181}{m}$. Đó là O1 và K1, các [thủy triều chu kì một ngày]{.idx key="thủy triều!chu kì một ngày, O1 và K1"} mà Chương 13 của M1 đã quy cho độ nghiêng của quỹ đạo Mặt Trăng. Phổ tìm ra các chu kì của thủy triều mà không cần bất kì mô hình nào của thủy triều.

::: figure fig:fou-tide-spectrum {fig=m2-09-tide-spectrum width=1}
(a) Mực nước biển theo từng giờ ở Boston trong tháng 1 năm 2025, so với mực nước biển trung bình [@noaa2026]. (b) Phổ biên độ của nó, từ chương trình của @sim:fou-fourier, không có cửa sổ (màu xám) và với cửa sổ Hann (màu nhấn). Hãy tìm ba đỉnh có tên, và các gợn nhỏ của đường cong màu xám quanh M2.
:::

@ex:fou-tide-resolution đã dự đoán rằng bản ghi này chỉ vừa đủ tách được các cặp. K1 và O1 cách nhau $2{,}27$ ô, gần giới hạn, vậy mà chúng vẫn hiện ra thành hai đỉnh. Chúng có độ lớn tương tự nhau, và không có vạch lớn nào nằm bên cạnh chúng. S2 cách M2 $2{,}1$ ô, một khoảng cách gần như vậy, nhưng nó nằm cạnh một vạch lớn hơn nó nhiều lần. @fig:fou-tide-zoom phóng to vùng này. Tại tần số của S2, phổ Hann bằng $\qty{0.164}{m}$, thấp hơn đỉnh của M2 $18{,}2$ dB, và nó không có đỉnh riêng: nó là một chỗ vai trên sườn của M2. Chỗ vai này có phải chỉ là mép của M2? Hãy so sánh với phổ Hann mà riêng M2 sẽ cho trên cùng 744 giờ, đường cong nét đứt. Tại tần số của S2, phổ này thấp hơn đỉnh $37$ dB. Bản ghi cao hơn nó $19$ dB, nên chỗ vai là một vạch thật. Biên độ của bản ghi tại đúng tần số của S2, không có cửa sổ, là $\qty{0.248}{m}$, thấp hơn M2 $14{,}6$ dB, và phép khớp của Chương 13 của M1 đã tìm được $\qty{0.19}{m}$ cho S2. Ở Boston, S2 nhỏ hơn M2 nhiều, khoảng một phần bảy của nó.

::: figure fig:fou-tide-zoom {fig=m2-09-tide-zoom width=1}
Phổ Hann của bản ghi Boston gần hai chu kì mỗi ngày, tính bằng decibel dưới đỉnh của M2 (màu nhấn), và phổ Hann mà riêng M2 sẽ cho (nét đứt). Các dấu nhỏ chỉ N2, M2 và S2. Hãy so sánh hai đường cong tại S2 và tại N2.
:::

N2 chỉ cách M2 $1{,}1$ ô. Tại tần số của nó, bản ghi thấp hơn đỉnh của M2 $6{,}8$ dB, gần với mức $7{,}8$ dB của riêng M2. Không có đỉnh và không có chỗ vai rõ ràng: bản ghi này không thể cho thấy N2. Phổ không có cửa sổ có vẻ làm tốt hơn, vì nó có các đỉnh gần N2 và S2. Nhưng nó cũng có các đỉnh ở $1{,}82$, $1{,}85$, $1{,}98$, $2{,}04$, $2{,}08$ và $\qty{2.11}{d^{-1}}$, nơi không có thủy triều nào. Chúng là các [búp phụ]{.idx} của M2, cách nhau khoảng một ô, và các đỉnh gần N2 và S2 bị trộn lẫn với chúng; độ cao của các đỉnh đó không phải là biên độ của N2 và S2. Cửa sổ Hann loại bỏ các búp phụ và chỉ cho thấy những gì bản ghi có thể phân giải. Để thấy N2 thành một đỉnh riêng, cần một bản ghi dài hơn. Cách còn lại, được dùng ở Chương 13 của M1, là khớp các vạch tại các tần số đã biết bằng phương pháp [bình phương tối thiểu]{.idx key="khớp bình phương tối thiểu"}.

::: check chk:fou-spectra
1. Một người đàn ông và một người phụ nữ nói cùng một nguyên âm. Điều gì khác nhau trong phổ của họ, và điều gì gần như giữ nguyên?
2. Một phổ cho thấy các đỉnh ở $\qty{450}{Hz}$, $\qty{675}{Hz}$ và $\qty{900}{Hz}$ và không có gì ở dưới. Độ cao là bao nhiêu?
3. Một phổ đồ cần tách hai họa âm cách nhau $\qty{50}{Hz}$. Với cửa sổ Hann, mỗi cửa sổ phải dài khoảng bao nhiêu?
:::
