function testNMFCoeffs = nmfCoeffsTestData(W, testDataObj)

	V = testDataObj.data;
	[M, N] = size(V);
	[M1, K] = size(W);

	if M ~= M1
		fprintf('ERROR: dimension mismatch between V and W');
	end

	H = zeros(K, N);

    
	for n = 1: N
        options = optimset('Display', 'off');
		H(:, n) = quadprog( W'*W, -1*W'*V(:, n), -1* eye(K), zeros(K,1), [], [], [],[],[] , options);  % quadprog for nonnegative least square
	end
	H = max(H,eps);

	testNMFCoeffs = struct('emotionNames',testDataObj.emotionNames,'emotion',testDataObj.emotion,'timeSeriesId',testDataObj.timeSeriesId,'H',H);

end