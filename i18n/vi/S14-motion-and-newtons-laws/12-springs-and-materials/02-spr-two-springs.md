---
title: Hai lò xo
source: content/S14-motion-and-newtons-laws/12-springs-and-materials/02-spr-two-springs.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Lò xo quá cứng hay quá mềm cho một việc có thể được thay đổi: ghép thêm lò xo thứ hai vào nó. Bạn có thể treo lò xo thứ hai dưới lò xo thứ nhất, hoặc đặt hai lò xo cạnh nhau. Hai cách cho kết quả ngược nhau, và định luật Hooke (@law:spr-hooke) cho biết mỗi kết quả lớn tới đâu.

## Lò xo mắc nối tiếp

Treo một lò xo vào móc, treo lò xo thứ hai vào đầu dưới của nó, rồi treo vật vào lò xo thứ hai. Hai lò xo nối đuôi nhau theo cách này là *mắc nối tiếp*. @fig:spr-series-parallel (b) vẽ hai lò xo giống nhau mắc nối tiếp, có vật treo bên dưới.

Cặp lò xo giãn bao nhiêu? Mỗi lò xo trong cặp chịu toàn bộ vật treo. Lò xo dưới giữ vật treo, còn lò xo trên giữ lò xo dưới, và qua nó, giữ vật treo. Nếu các lò xo nhẹ, lò xo trên chịu cùng lực $F$ như lò xo dưới. Mỗi lò xo giãn một lượng riêng, và các độ giãn cộng lại:
$$ x = \frac{F}{k_1} + \frac{F}{k_2} , $$
trong đó $k_1$ và $k_2$ là độ cứng của hai lò xo. Cặp lò xo hoạt động như một lò xo có độ cứng $k = F/x$, nên
$$ \frac{1}{k} = \frac{1}{k_1} + \frac{1}{k_2} . $$ {#eq:spr-series}

Hai lò xo giống nhau mắc nối tiếp giãn gấp đôi một lò xo, nên cặp lò xo có độ cứng bằng một nửa. Điều này trả lời phần Dự đoán của chương, vì dây dài gấp đôi giống như hai dây ngắn nối đuôi nhau. Mỗi nửa chịu toàn bộ vật treo và giãn bằng dây ngắn, nên dây dài giãn gấp đôi. @sec:spr-materials phát triển tiếp ý này.

## Lò xo mắc song song

Giờ hãy treo hai lò xo cạnh nhau vào cùng một thanh dầm, và nối hai đầu dưới bằng một thanh nhẹ. Treo vật vào giữa thanh, để thanh nằm ngang. Hai lò xo cùng chia nhau vật treo theo cách này là *mắc song song*, @fig:spr-series-parallel (c).

Thanh nằm ngang, nên hai lò xo có cùng độ giãn $x$. Chúng chia nhau vật treo, và hai lực kéo lên thanh của chúng cộng lại bằng trọng lượng vật treo: $F = k_1 x + k_2 x$. Cặp lò xo hoạt động như một lò xo có
$$ k = k_1 + k_2 . $$ {#eq:spr-parallel}

Khi hai lò xo giống nhau mắc song song, mỗi lò xo chịu một nửa vật treo. Mỗi lò xo chỉ giãn bằng nửa lò xo đơn mang cả vật, nên cặp có độ cứng gấp đôi một lò xo. Các quy tắc này đúng với lò xo nhẹ, dưới giới hạn tỉ lệ. Với lò xo mắc song song, vật còn phải treo ở giữa thanh.

::: figure fig:spr-series-parallel {fig=s14-12-series-parallel width=1 interactive=spr-series-parallel}
Các lò xo \qty{200}{N/m}, vẽ theo tỉ lệ, cùng mang vật treo \qty{10}{N}. (a) Một lò xo. (b) Hai lò xo mắc nối tiếp. (c) Hai lò xo mắc song song, nối bằng một thanh nhẹ. Các đường nét đứt đánh dấu đầu dưới của mỗi bộ khi không treo vật. Hãy nhìn độ giãn của mỗi bộ.
:::

::: example ex:spr-two (Hai lò xo mắc nối tiếp và mắc song song)
Hai lò xo giống nhau, mỗi lò xo có $k_1 = k_2 = \qty{200}{N/m}$. Một vật nặng \qty{10}{N} được treo vào chúng. Tìm độ giãn và độ cứng của cặp lò xo (a) khi mắc nối tiếp và (b) khi mắc song song.

Dữ kiện: $k_1 = k_2 = \qty{200}{N/m}$, $F = \qty{10}{N}$. Các lò xo nhẹ, và vật treo vẫn dưới giới hạn tỉ lệ của chúng.

Ước lượng: một lò xo đơn sẽ giãn $10/200$ mét, tức \qty{5}{cm}. Khi mắc nối tiếp, độ giãn phải khoảng gấp đôi số này, còn khi mắc song song thì khoảng một nửa.

(a) Khi mắc nối tiếp, mỗi lò xo chịu cả \qty{10}{N} và giãn $F/k_1 = \qty{0.050}{m}$. Các độ giãn cộng lại:
$$ x = \qty{0.050}{m} + \qty{0.050}{m} = \qty{0.100}{m} . $$
Theo @eq:spr-series, $1/k = 1/200 + 1/200$ tính bằng mét trên niutơn, nên $k = \qty{100}{N/m}$.

(b) Khi mắc song song, mỗi lò xo chịu một nửa vật treo, \qty{5.0}{N}, nên
$$ x = \frac{\qty{5.0}{N}}{\qty{200}{N/m}} = \qty{0.025}{m} . $$
Theo @eq:spr-parallel, $k = \qty{200}{N/m} + \qty{200}{N/m} = \qty{400}{N/m}$.

Đơn vị: niutơn chia cho N/m cho mét.

Kiểm tra: ở mỗi trường hợp, $F/k$ lại cho cùng độ giãn: $10/100 = 0{,}100$ và $10/400 = 0{,}025$, tính bằng mét. Cặp mắc nối tiếp mềm gấp bốn lần cặp mắc song song.
:::

Trong hình động của @fig:spr-series-parallel, bạn có thể chuyển giữa hai cách ghép lò xo và thay đổi vật treo.

## Ô tô trên bốn lò xo

Ô tô tựa trên bốn lò xo, mỗi lò xo ở phía trên một bánh xe, @fig:spr-car. Thân xe ép lên cả bốn lò xo cùng lúc, nên các lò xo mắc song song và độ cứng của chúng cộng lại. Xét ô tô có mỗi lò xo với $k = \qty{30000}{N/m}$, nên cả bốn lò xo có $k = \qty{120000}{N/m}$. Xe lún xuống bao nhiêu khi bốn người có tổng khối lượng \qty{300}{kg} bước vào? Trọng lượng \qty{2943}{N} của họ làm xe lún xuống
$$ x = \frac{\qty{2943}{N}}{\qty{120000}{N/m}} = \qty{0.0245}{m} , $$
khoảng \qty{2.5}{cm}.

::: figure fig:spr-car {fig=s14-12-car width=0.9}
Ô tô nhìn từ bên cạnh, với một lò xo giữa thân xe và mỗi bánh xe. Ta thấy hai trong bốn lò xo; hai lò xo kia nằm phía sau. (a) Xe không có người. (b) Cùng xe đó có bốn người. Độ lún được vẽ lớn hơn thực tế. Hãy nhìn khoảng hở giữa thân xe và các bánh xe.
:::

Lò xo của ô tô cứng, nhưng không quá cứng. Trên đường xóc, chúng cho bánh xe chuyển động lên xuống, trong khi thân xe chuyển động ít hơn nhiều. Vật treo trên lò xo, khi bị kéo xuống rồi thả ra, sẽ nhấp nhô lên xuống. Tập M2 nghiên cứu chuyển động này. Lò xo bị kéo giãn cũng tích trữ năng lượng, như Tập S15 cho thấy.

::: check chk:spr-two-springs
1. Hai lò xo \qty{50}{N/m} được treo mắc nối tiếp. Tìm độ cứng của cặp lò xo.
2. Cũng hai lò xo đó được treo mắc song song. Tìm độ cứng của cặp lò xo.
3. Một vật treo làm một lò xo giãn \qty{4.0}{cm}. Cùng vật đó làm hai lò xo như thế giãn bao nhiêu khi mắc nối tiếp, và khi mắc song song?
4. Vì sao mỗi lò xo trong cặp mắc nối tiếp chịu toàn bộ vật treo?
5. Ô tô tựa trên bốn lò xo, mỗi lò xo \qty{25000}{N/m}. Xe lún xuống bao nhiêu khi một người \qty{70}{kg} bước vào?
:::
